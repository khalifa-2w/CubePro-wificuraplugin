## Support

If this plugin helped you, you can support development here:

<a href='https://ko-fi.com/A2G82CVB7U' target='_blank'><img height='96' style='border:0px;height:96px;' src='https://storage.ko-fi.com/cdn/kofi2.png?v=6' border='0' alt='Buy Me a Coffee at ko-fi.com' /></a>

> **Note:** This plugin is untested on physical hardware—I extracted and reverse-engineered the CubePro firmware to map out its network protocol and file-transfer behavior. Feedback and test results are welcome!

# Cube Pro Wi-Fi Sender (Cura Plugin)

A Cura plugin that sends encrypted `.cubepro` print files directly to a **3D Systems CubePro** printer (CubePro, CubePro Duo, and CubePro Trio) over Wi-Fi.

It combines:
- The **`.cubepro` export pipeline** from [mirdoc/Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) (`CubeproWriter`)
- **Cube Pro Wi-Fi send/discovery logic** (UDP discovery, TCP control/data transfer on ports `25000` / `25001`, CRC verification, `BUILD_START`)

## Features

- **Send to Cube Pro from Cura** via the network output device / button (and also from *Extensions → Cube Pro Wi-Fi → Send to Cube Pro (Wi-Fi)...*).
- **Progress bar while sending** (upload/verification status), then a **"Sent Successfully!"** confirmation with the **Build ID**.
- **Auto-discovery + remembered printer**: saves the last printer IP, tries a fast direct TCP reconnect on startup, falls back to UDP discovery, and auto-selects when only one printer is found.
- **Offline/standby registration**: if the printer is off at startup, the saved printer is still registered and its status updates when it comes online.
- **First-run language selector** (English / Español), saved for future runs.

## Requirements

- **UltiMaker Cura 5.6** (only 5.6 was tested; other 5.x versions may work depending on API compatibility).
- [Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) installed (this plugin uses its `CubeproWriter` to generate `.cubepro` files; it does **not** reimplement `.cubepro` encoding).
- A CubePro / Duo / Trio printer reachable on the same network.

## Installation (Manual)

1. Install **Cura-CubePrinterPlugin** first and restart Cura.
2. Copy the plugin folder into your Cura plugins directory, e.g.:
   - Windows: `%APPDATA%\cura\<version>\plugins\CubeProWifiSupport\`
3. Restart Cura.

> The plugin folder should contain `__init__.py`, `plugin.json`, and `CubeProWifiSender.py` (as in `files/plugins/CubeProWifiSupport/`).

## Usage

1. Slice/prepare your model in Cura using the CubePro setup provided by `CubePrinterPlugin`.
2. Press the **Cube Pro Wi-Fi** send button (or use *Extensions → Cube Pro Wi-Fi → Send to Cube Pro (Wi-Fi)...*).
3. On first run, pick your language (English / Español).
4. The plugin connects to the saved printer (or discovers one), shows a progress bar while sending, then shows **Sent Successfully!** with the Build ID.

### Where the Printer IP Is Saved

Cura stores preferences in:
- Windows: `%APPDATA%\cura\<version>\cura.cfg`

Under:
```ini
[cubepro_wifi_sender]
last_printer_ip = ...
last_printer_name = ...
auto_connect = True
language = en
language_selected = True
```

## How It Works

1. Collects sliceable objects from the current Cura scene.
2. Generates encrypted `.cubepro` bytes via the installed `CubeproWriter`.
3. Discovers/contacts the Cube Pro (UDP `30303` / `25000` -> TCP control port `25000`).
4. Uploads `uint64_le(size) + cubepro_bytes` to the printer-provided data port (`25001`), waits for CRC verification (`file_state == 0`), then issues `BUILD_START`.

## Notes / Limitations

- The Cube Pro `.cubepro` export depends on the CubePro machine/material configuration from `CubePrinterPlugin` (so Cura emits the expected BFB G-code format).
- Wi-Fi protocol behavior is based on reverse-engineered CubePro firmware; messages may vary slightly by firmware revision.
- No print-start settings are exposed yet (sends the file and issues `BUILD_START`).

## Credits

- [mirdoc/Cura-CubePrinterPlugin](https://github.com/mirdoc/Cura-CubePrinterPlugin) for the CubePro export/writer pipeline.
- Cube Pro Wi-Fi protocol reverse-engineered from CubePro firmware (`Image695.hex`) and ported from my Cube 3 Wi-Fi Sender plugin.
