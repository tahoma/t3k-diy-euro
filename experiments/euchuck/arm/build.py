"""Cross-link size probes only. Never flash these images.

CHUCK_DIR=... SK_DIR=... PEDAL_DIR=... python3 build.py NEW_OUTPUT_DIRECTORY
Inputs are the ChucK source root, sk-engines source root and initialized pedal tree.
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
MCU = ["-mcpu=cortex-m7", "-mthumb", "-mfpu=fpv5-d16", "-mfloat-abi=hard"]
SECTIONS = ["-fdata-sections", "-ffunction-sections"]
CXX = "arm-none-eabi-g++"


def build_chuck(core, sk, out):
    # Read the pinned script as data. Skip its network, source patching and MIDI steps.
    # shakfu/sk-engines 05e37369e9b553a4de421b54bd08975bcd3a9161
    pins = {
        "scripts/fetch_chuck.sh": "77f93706cf20ab9ef71941b15d77e9fe2bc5263e62be7ac239bf142286ff9e4d",
        "src/engine/chuck/chuck_alloc.cpp": "112a5c35305fa6f0edc0cef2571b949589c47acde3243e5b54973ad671b23504",
        "src/engine/csound/csound_pool.h": "811a410268de754f1a7b2aaa33630bf9e7dc124a8eaf856dc4e9b94ec6f9bb73",
    }
    for path, expected in pins.items():
        if hashlib.sha256((sk / path).read_bytes()).hexdigest() != expected:
            sys.exit(f"Expected the documented sk-engines revision of {path}")
    script = (sk / "scripts/fetch_chuck.sh").read_text()
    shim = out / "shim"
    for name, body in re.findall(
        r"""^cat > "\$shim/(.+?)" <<'EOF'\n(.*?)^EOF$""", script, re.MULTILINE | re.DOTALL
    ):
        path = shim / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
    for name in ["netinet/in.h", "arpa/inet.h", "sys/socket.h", "sys/termios.h"]:
        path = shim / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("#pragma once\n")

    def words(key):
        return re.search(rf'^{key}="([^"]+)"', script.replace("\\\n", " "), re.MULTILINE)[1].split()

    flags = MCU + ["-Os", *SECTIONS, *words("DEFS"), "-D__DISABLE_MIDI__", "-I", core, "-I", shim]
    cxxflags = [*flags, "-std=c++17", "-include", shim / "ck_prelude.h"]
    cpp = words("CPP_SRCS")
    cpp.remove("midiio_rtmidi")
    sources = [core / f"{s}.cpp" for s in cpp] + [core / f"{s}.c" for s in words("C_SRCS")]
    sources.append(shim / "chuck_posix_stubs.c")
    objects = out / "objs"
    objects.mkdir()
    with (out / "compile.log").open("w") as log:

        def compile_source(src):
            command = [CXX, *cxxflags] if src.suffix == ".cpp" else ["arm-none-eabi-gcc", *flags]
            subprocess.run(
                [*command, "-c", src, "-o", objects / f"{src.stem}.o"], check=True, stdout=log, stderr=log
            )

        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(compile_source, sources))
        subprocess.run(["arm-none-eabi-ar", "rcs", "libchuck.a", *sorted(objects.glob("*.o"))], check=True)
        subprocess.run(
            [
                CXX,
                *MCU,
                *SECTIONS,
                "-std=c++17",
                "-Os",
                "-D__PROGRAM_START=__main",
                "-Ipedal/libDaisy/Drivers/CMSIS_5/CMSIS/Core/Include",
                "-I",
                sk / "src",
                "-include",
                "stdint.h",
                "-include",
                "cmsis_gcc.h",
                "-c",
                sk / "src/engine/chuck/chuck_alloc.cpp",
                "-o",
                "chuck_alloc.o",
            ],
            check=True,
            stdout=log,
            stderr=log,
        )
        for name in ["dsp", "probe", "before-relocation"]:
            src = "dsp.cpp" if name == "dsp" else "probe.cpp"
            extra = ["-DUNRELOCATED"] if name == "before-relocation" else []
            subprocess.run(
                [CXX, *cxxflags, *extra, "-c", HERE / src, "-o", f"{name}.o"], check=True, stdout=log, stderr=log
            )


def linker(source, target):
    # Reserve the entire bank, then capture this one large table before the generic .bss.
    text = Path(source).read_text()
    bss = ".bss (NOLOAD) :"
    if text.count("LENGTH = 7936K") != 1 or text.count(bss) != 1:
        sys.exit(f"Unexpected linker layout in {source}")
    text = text.replace("LENGTH = 7936K", "LENGTH = 5888K")
    relocation = """.ck_symbols (NOLOAD) :
    {
        __ck_sym_start = .;
        *chuck_symbol.o(.bss._ZL9hashtable)
        __ck_sym_end = .;
    } > SDRAM
    ASSERT(SIZEOF(.ck_symbols) == 261388, "unexpected ChucK symbol table size")
    """
    Path(target).write_text(text.replace(bss, relocation + bss))


def link(name, objects, script, *keep):
    command = [
        CXX,
        *objects,
        "chuck_alloc.o",
        "libchuck.a",
        "-Wl,--wrap=malloc,--wrap=calloc,--wrap=free,--wrap=realloc",
        *[f"-u{symbol}" for symbol in keep],
        "-u_printf_float",
        *MCU,
        "--specs=nano.specs",
        "--specs=nosys.specs",
        f"-T{script}",
        "-Lpedal/libDaisy/build",
        "-ldaisy",
        "-lc",
        "-lm",
        "-lnosys",
        f"-Wl,-Map={name}.map,--cref",
        "-Wl,--gc-sections",
        "-Wl,--print-memory-usage",
        "-o",
        f"{name}.elf",
    ]
    log = Path(f"{name}.log")
    with log.open("w") as stream:
        result = subprocess.run(command, check=False, stdout=stream, stderr=stream)
    report = log.read_text()
    if name == "before-relocation":
        overflow = re.search(r"region .SRAM. overflowed by \d+ bytes", report)
        if not result.returncode or not overflow or "undefined reference" in report:
            sys.exit(f"Expected the unrelocated SRAM overflow, inspect {log}")
        print(name, overflow[0])
        return
    result.check_returncode()
    # Guard against a misleadingly small image from dead-code elimination.
    symbols = subprocess.check_output(["arm-none-eabi-nm", "-SC", "--defined-only", f"{name}.elf"], text=True)
    expected = ["ChucK::init()", "ChucK::compileCode(", "ChucK::run(", "__wrap_malloc", *keep]
    if name != "combined":
        expected.extend(["init_engine", "render48", "audio("])
    for symbol in expected:
        if symbol not in symbols:
            sys.exit(f"{name} missing {symbol}")
    for symbol in ["nam_state", "nam_a2lite_process", "daisyconvol::ConvEngine::Process(", "arm_cfft_f32"]:
        if (symbol in symbols) != (name == "combined"):
            sys.exit(f"Unexpected pedal DSP linkage in {name} for {symbol}")
    subprocess.run(["arm-none-eabi-objcopy", "-O", "binary", "-S", f"{name}.elf", f"{name}.bin"], check=True)
    print(name, Path(f"{name}.bin").stat().st_size, "bytes")
    print(report[report.index("Memory region") :])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    chuck, sk, repo = [Path(os.environ[k]).resolve() for k in ("CHUCK_DIR", "SK_DIR", "PEDAL_DIR")]
    out = Path(sys.argv[1]).resolve()
    if any(root in out.parents for root in [chuck, sk, repo, HERE.parents[2]]):
        sys.exit("Choose a new output directory outside all source trees")
    out.mkdir(parents=True)
    os.chdir(out)
    subprocess.run([CXX, "--version"], check=True)
    Path("pedal").mkdir()
    for filename in ["Makefile", "t3k_pedal.cpp", "t3k_pedal.h", "eq3band.h"]:
        shutil.copyfile(repo / filename, Path("pedal") / filename)
    for name in ["libDaisy", "embedded", "daisyConvol"]:
        shutil.copytree(repo / name, Path("pedal") / name, ignore=shutil.ignore_patterns(".git", "build"))
    with open("normal.log", "w") as log:
        subprocess.run(["make", "-j6"], cwd="pedal", stdout=log, stderr=log, check=True)
        # Reuse the pinned BSP's board defines and include paths without the pedal's DSP flags.
        subprocess.run(
            ["make", "-f", "-", "ck1.o", "ck2.o"],
            cwd="pedal",
            check=True,
            stdout=log,
            stderr=log,
            text=True,
            env=dict(os.environ, BOARD=str(HERE / "board.cpp")),
            input="""LIBDAISY_DIR = libDaisy
SYSTEM_FILES_DIR = libDaisy/core
APP_TYPE = BOOT_QSPI
include libDaisy/core/Makefile
ck%.o:
\t$(CXX) $(MCU) $(C_DEFS) $(C_INCLUDES) -O2 -fdata-sections -ffunction-sections -fno-exceptions -fshort-enums -fno-rtti -std=gnu++17 -DCHANNELS=$* -c "$(BOARD)" -o $@
""",
        )
    print("pedal", Path("pedal/build/t3k_pedal.bin").stat().st_size, "bytes")
    build_chuck(chuck / "src/core", sk, out)
    stock = "pedal/build/t3k_pedal.lds"
    linker(stock, "probe.lds")
    linker("pedal/libDaisy/core/STM32H750IB_qspi.lds", "daisy.lds")
    pedal = [
        f"pedal/build/{name}.o"
        for name in [
            "nam_a2lite",
            "namb_reader",
            "arm_cfft_f32",
            "arm_cfft_radix8_f32",
            "arm_rfft_fast_f32",
            "arm_common_tables",
            "cmsis_bitreversal",
            "startup_stm32h750xx",
            "t3k_pedal",
            "conv_engine",
            "fft_backend_cmsis",
        ]
    ]
    keep = ("init_chuck_probe", "run_chuck_probe")
    link("before-relocation", [*pedal, "before-relocation.o"], stock, *keep)
    link("combined", [*pedal, "probe.o"], "probe.lds", *keep)
    for name in ["ck1", "ck2"]:
        link(name, ["pedal/build/startup_stm32h750xx.o", f"pedal/{name}.o", "dsp.o"], "daisy.lds", "warm_recall")


if __name__ == "__main__":
    main()
