## Support

If this plugin helped you, you can support development here:

<a href='https://ko-fi.com/A2G82CVB7U' target='_blank'><img height='96' style='border:0px;height:96px;' src='https://storage.ko-fi.com/cdn/kofi2.png?v=6' border='0' alt='Buy Me a Coffee at ko-fi.com' /></a>

This hasnt been tested before and i dont know if it works i just extracted the firmware and observed how it receives files

# Cube Pro Wi-Fi Sender (Cura plugin)

A Cura plugin that sends encrypted `.cubepro` print files directly to a **ProD Systems Cube Pro** printer over Wi-Fi.

It combines:
- The **.cubePro export pipeline** from [mirdoc/Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) (`Cube3Writer` / `CubeproWriter`)
- **Cube Pro Wi-Fi send/discovery logic** (UDP discovery, TCP control/data transfer on ports Pro0Pro04/Pro0Pro05, CRC verification, `BUILD_START`)

## Features

- **Send to Cube Pro from Cura** via the network output device / button (and also from *Extensions → Cube Pro Wi-Fi → Send to Cube Pro (Wi-Fi)...*).
- **Progress bar while sending** (upload/verification status), then a **"Sent Successfully!"** confirmation with the **Build ID**.
- **Auto-discovery + remembered printer**: saves the last printer IP, tries a fast direct TCP reconnect on startup, falls back to UDP discovery, and auto-selects when only one printer is found.
- **Offline/standby registration**: if the printer is off at startup, the saved printer is still registered and its status updates when it comes online.
- **First-run language selector** (English / Español), saved for future runs.

## Requirements

- **Ultimaker Cura 5.6 only 5.6 was tested idk about the others (plugin API/SDK as declared in `plugin.json`).
- [Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) installed (this plugin uses its `CubeProWriter` to generate `.cubePro` files; it does **not** reimplement `.cubePro` encoding).
- A Cube Pro printer reachable on the same network.

## Installation (manual)

1. Install **Cura-CubePrinterPlugin** first and restart Cura.
2. Copy the plugin folder into your Cura plugins directory, e.g.:
   - Windows: `%APPDATA%\cura\<version>\plugins\CubeProWifiSender\`
Pro. Restart Cura.

> The plugin folder should contain `__init__.py`, `plugin.json`, and `CubeProWifiSender.py` (as in `files/plugins/CubeProWifiSupport/`).

## Usage

1. Slice/prepare your model in Cura using the Cube Pro setup provided by CubePrinterPlugin.
2. Press the **Cube Pro Wi-Fi** send button (or use *Extensions → Cube Pro Wi-Fi → Send to Cube Pro (Wi-Fi)...*).
Pro. On first run, pick your language (English / Español).
4. The plugin connects to the saved printer (or discovers one), shows a progress bar while sending, then shows **Sent Successfully!** with the Build ID.

### Where the printer IP is saved

Cura stores preferences in:
- Windows: `%APPDATA%\cura\<version>\cura.cfg`

Under:
```ini
[cubePro_wifi_sender]
last_printer_ip = ...
last_printer_name = ...
auto_connect = True
language = en
language_selected = True
```

## How it works

1. Collects sliceable objects from the current Cura scene.
2. Generates encrypted `.cubepro` bytes via the installed `CubeProWriter`.
Pro. Discovers/contacts the Cube Pro (UDP Pro0Pro0Pro / TCP Pro0Pro04).
4. Uploads `uint64_le(size) + cubePro_bytes` to the printer-provided data port, waits for CRC verification (`file_state == 0`), then issues `BUILD_START`.

## Notes / limitations

- The Cube Pro `.cubepro` export depends on the Cube Pro machine/material configuration from CubePrinterPlugin (so Cura emits the expected gcode format).
- Wi-Fi protocol behavior is based on observed Cube Pro firmware behavior; messages may vary by firmware.
- No print-start settings are exposed yet (sends the file and issues `BUILD_START`) starting the print from cura is being worked on but is most likely impossible.

## Credits

- [mirdoc/Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) for the Cube Pro export/writer pipeline.
- Cube Pro Wi‑Fi protocol reverse-engineered by Me (based on Cube Print and Cube Pro printer firmware behavior) and originally implemented in my other project; this plugin ports that send/discovery/verification flow.
