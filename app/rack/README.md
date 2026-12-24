# euT3K Rack programmer

Program the four-slot bank of a compatible euT3K or euT3Ks Rack module from TONE3000 or local files. This optional local build shares the pedal app’s preview components, OAuth client, model conversion, cabinet processing and V2 bank writer. It has no hardware programming commands.

## Run locally

Use Node 22.18 or later with native TypeScript support. Start at the fork root. The pinned embedded submodule supplies the A2-Lite reference capture and notices.

```sh
git submodule update --init -- embedded
cd app
npm ci
npm run build:rack
npm run test:rack
npm run start:rack -- --open
```

The local service uses [localhost port 3001](http://localhost:3001/). Stop it with Control-C. On macOS, double-click **Start euT3K.command** in the app directory after building. Rebuild after source changes. The standard `npm run build` produces the pedal app in `dist/`. The Rack build uses `dist-rack/` and excludes firmware staged for the pedal.

## Choose models

1. For local captures, open [Local files](http://localhost:3001/?local=1). The included reference starts in P1. Supply a 48 kHz A2-Lite `.nam` or `.namb` file with 1,871 weights. Optionally add a second capture or a 48 kHz WAV cabinet impulse.
2. For cloud captures, register `http://localhost:3001` without a trailing slash in the [TONE3000 API key settings](https://www.tone3000.com/settings). Open the [programmer](http://localhost:3001/), enter only the publishable client ID, allow pop-ups for localhost and use **Browse TONE3000**. Keep the secret key on TONE3000.
3. Browser selections are independent of the module. Connection settings let you forget the client ID, session and stored selections in this browser. Restoring cloud presets requires account access to download the models again.

## Send to Rack

1. On the desired module choose **PROG → Link slots 1–4 to browser**. Save a new `.eut3k` file in `~/Music/euT3K/` using a unique name per instance. If another browser tab opens, return to the tab with your selections.
2. Check the **Rack link** filename and slot list. Confirm that PROG still shows **Linked 1–4**. For one cloud slot use **Send preset N to Rack**. **Replace all four presets** and **Send to Rack** on the local files page replace all four slots, including empty entries.
3. The programmer validates the current link and verifies the bytes written. A file can outlive its Rack link. Check the module display for the playing preset. Turn SEL to browse, then click the knob without dragging or click the numeric display to load. With SEL.CV patched, CV owns selection.
4. Save the patch in Rack to retain the bank. After reopening, create a fresh link. To edit an existing bank or import a V2 file, use the [local bank editor](http://localhost:3001/PROG.html).

For manual transfer, download the bank as a `.bin`, disconnect the module’s browser link and choose **PROG → Import bank…**. This replaces four slots. Keep patches, link files, banks and credentials outside the repository.

## Local service and file access

The service accepts same-origin requests on localhost. On macOS and Linux it looks for validated links directly in `~/Music/euT3K/`. For a link elsewhere, set `EUT3K_LINK` to its absolute path before starting the service. Chrome and Edge can also select a file through the browser picker. Use manual export/import where neither route is available.

```sh
EUT3K_LINK="$HOME/Documents/euT3K.eut3k" npm run start:rack
```

Optionally set `EUT3K_AUTOSAVE` to the absolute path of a Rack autosave `patch.json`. **Autosave matches** indicates that a recent autosave contains the same four bank entries in a single compatible module. It cannot determine whether the module is still linked or which DSP is playing. Autosave access is off by default.

## Verification

`npm run test:rack` exercises generated banks, link validation, stale edits, isolated file updates and browser file handles. For an end-to-end check, start with a disposable P1 reference, send only P2, and verify P1 stays intact. Replace the bank with only P2 selected and verify P1 clears. Cancel another send and check the link remains byte-identical. Open the link in the bank editor and compare the exported V2 file to the link after its 16-byte header.

This is a simulator-specific entry point. [tahoma/t3k-diy-euro#212](https://github.com/tahoma/t3k-diy-euro/issues/212) tracks choosing hardware or simulator transports within one editor. Hardware flashing and device qualification remain separate.

The Rack integration is by Tahoma Toelkes. The build carries the pedal license and the embedded project’s license and notices with the reference capture.
