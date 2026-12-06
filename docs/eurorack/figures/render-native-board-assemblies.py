#!/usr/bin/env python3
"""Render the current native board and stack GLBs with Blender in background mode."""

import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector


VIEWS = (
    ("dev-v1", "dev-v1", (0.53, -0.73, 1.55)),
    ("dev-v1", "dev-v1-back", (0.53, -0.73, -1.55)),
    ("dev-v2", "dev-v2", (0.65, -0.55, 1.70)),
    ("dev-v2", "dev-v2-back", (0.65, -0.55, -1.70)),
    ("processor", "processor-seed", (0.90, -0.35, -1.40)),
    ("processor", "processor-mating", (0.90, -0.35, 1.40)),
    ("mono-io", "mono-io", (0.65, -0.55, 1.55)),
    ("mono-io", "mono-io-back", (0.65, -0.55, -1.55)),
    ("stereo-io", "stereo-io", (0.65, -0.55, 1.55)),
    ("stereo-io", "stereo-io-back", (0.65, -0.55, -1.55)),
    ("mono-mated", "mono-mated", (1.85, -0.60, -1.05)),
    ("mono-mated", "mono-mated-front", (1.85, -0.60, 1.05)),
    ("mono-mated", "mono-mated-exploded", (1.85, -0.60, -0.95)),
    ("stereo-mated", "stereo-mated", (1.85, -0.60, -1.05)),
    ("stereo-mated", "stereo-mated-front", (1.85, -0.60, 1.05)),
    ("stereo-mated", "stereo-mated-exploded", (1.85, -0.60, -0.95)),
)


def darken_default_board_mask():
    """Give the imported PCB body high contrast against the white silkscreen."""
    kicad_green = (0.08, 0.20, 0.14)
    studio_green = (0.014, 0.038, 0.026, 1.0)
    adjusted = {}
    for mesh in bpy.data.meshes:
        if not mesh.name.partition(".")[0].endswith("_PCB"):
            continue
        for index, material in enumerate(mesh.materials):
            if material is None or material.node_tree is None:
                continue
            shader = next((node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED"), None)
            if shader is None or not all(
                math.isclose(channel, expected, abs_tol=1e-5)
                for channel, expected in zip(shader.inputs["Base Color"].default_value, kicad_green)
            ):
                continue
            if material.name not in adjusted:
                replacement = material.copy()
                replacement.name = "Dark green PCB mask"
                replacement.diffuse_color = studio_green
                inputs = replacement.node_tree.nodes[shader.name].inputs
                inputs["Base Color"].default_value = studio_green
                inputs["Specular IOR Level"].default_value = 0.18
                adjusted[material.name] = replacement
            mesh.materials[index] = adjusted[material.name]


def scene_bounds():
    return [
        obj.matrix_world @ Vector(corner)
        for obj in bpy.context.scene.objects if obj.type == "MESH"
        for corner in obj.bound_box
    ]


def camera_rotation(forward):
    right = forward.cross(Vector((0, 1, 0))).normalized()
    up = right.cross(forward).normalized()
    return Matrix((right, up, -forward)).transposed().to_quaternion()


def area_light(name, center, direction, size, power, scale):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = power * (scale / 0.15) ** 2
    data.shape = "DISK"
    data.size = size * scale
    light = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(light)
    light.location = center + scale * Vector(direction)
    light.rotation_euler = (center - light.location).to_track_quat("-Z", "Y").to_euler()
    return light


def render(model, output, view, exploded):
    darken_default_board_mask()
    processor = None
    if exploded:
        processor = bpy.data.objects["Shared Processing + Seed3"]
        mated_height = processor.location.z
        processor.location.z += math.copysign(0.020, processor.location.z)
    scene = bpy.context.scene
    bpy.context.view_layer.update()
    bounds = scene_bounds()
    if not bounds:
        raise ValueError(f"No mesh geometry in {model}")
    low = Vector(tuple(min(p[i] for p in bounds) for i in range(3)))
    high = Vector(tuple(max(p[i] for p in bounds) for i in range(3)))
    center = (low + high) / 2
    span = max(high - low)
    direction = Vector(view).normalized()
    camera = bpy.data.objects.new("Review camera", bpy.data.cameras.new("Review camera"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.location = center + direction * span * 3
    camera.rotation_euler = camera_rotation(-direction).to_euler()
    camera.data.type = "ORTHO"
    camera.data.clip_start = 0.001
    orientation = camera.rotation_euler.to_quaternion().inverted()
    frame = [orientation @ (point - center) for point in bounds]
    width = max(p.x for p in frame) - min(p.x for p in frame)
    height = max(p.y for p in frame) - min(p.y for p in frame)
    aspect = min(1.55, max(0.74, width / height))
    scene.render.resolution_x = round(1250 * min(1, aspect))
    scene.render.resolution_y = round(1250 / max(1, aspect))
    actual_aspect = scene.render.resolution_x / scene.render.resolution_y
    camera.data.ortho_scale = 1.10 * (max(width, height * actual_aspect)
                                     if actual_aspect >= 1 else max(width / actual_aspect, height))

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 20
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 6
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "AgX"
    world = bpy.data.worlds.new("Soft studio")
    world.use_nodes = True
    world.node_tree.nodes.get("Background").inputs[0].default_value = (0.35, 0.40, 0.47, 1)
    world.node_tree.nodes.get("Background").inputs[1].default_value = 0.35
    scene.world = world

    side = math.copysign(1, direction.z)
    lights = (
        area_light("Key", center, (-0.8, 0.5, 1.6 * side), 1.1, 3.3, span),
        area_light("Fill", center, (1.30, -0.75, 1.15 * side), 1.4, 1.8, span),
        area_light("Rear", center, (0.1, 1.35, -0.55 * side), 0.8, 1.0, span),
    )

    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)
    print(f"Rendered {output.name} from {model.name} · {len(bounds) // 8} mesh objects", flush=True)
    for obj in (camera, *lights):
        bpy.data.objects.remove(obj, do_unlink=True)
    if processor is not None:
        processor.location.z = mated_height


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    models, images = (Path(value).resolve() for value in args[:2])
    selected = set(args[2:])
    images.mkdir(parents=True, exist_ok=True)
    loaded = None
    for model, view, direction in VIEWS:
        if not selected or view in selected:
            source = models / f"{model}.glb"
            if source != loaded:
                bpy.ops.wm.read_factory_settings(use_empty=True)
                bpy.ops.import_scene.gltf(filepath=str(source))
                loaded = source
            render(source, images / f"{view}.png", direction,
                   exploded=view.endswith("-exploded"))


if __name__ == "__main__":
    main()
