<div align="center">

<img src="assets/voidsec-tools-logo.png" alt="VoidSec shield logo" width="124" />

# VoidSec Toolkit

### Red & Blue Team Tools

A compact, offline-first Windows app for security learning and local defensive checks.

</div>

VoidSec Toolkit keeps security references and simple defensive utilities in one place. Red Team entries are documentation and study references only. Blue Team utilities process the files you select on your own computer.

## Features

- Search the Red and Blue catalogs by name, description, category, or tag
- Normalize Persian Yeh/Kaf variants and half-space while searching
- Save favorites and filter by team
- Switch Persian/English and dark/light themes without restarting
- Compare a local file's SHA-256 with a reference value
- Open, filter, and export selected CSV or JSON logs locally
- Open official documentation links only when you click them

## Run from source

On Windows, install Python 3.10 or later with Tkinter, then run:

```powershell
py .\voidsec_tools.py
```

The catalog is read from `Data/tools.json`. Preferences are stored in `%APPDATA%\VoidSec\settings.json`.

## Build the portable Windows app

The portable Windows x64 build runs without a separate Python or .NET installation. Keep the whole output folder together when moving or extracting it. To rebuild from source:

```powershell
powershell -ExecutionPolicy Bypass -File .\build_windows.ps1
```

The build script installs PyInstaller and writes `dist\VoidSec Toolkit\VoidSec Toolkit.exe` with its bundled runtime files.

## Community

[Telegram channel](https://t.me/VoidSec79)
[Telegram bot](https://t.me/VoidSec79_Bot)

## Local processing and scope

Selected files are read locally. The app does not upload log or hash input. Saving a filtered report writes only to the destination you choose. Red Team links are references; the app does not run attack tools or scan targets.

## Design assets

The shield logo and multi-size Windows icon are derived from the supplied VoidSec PNG. Persian interface text uses the bundled [Vazirmatn font](fonts/Vazirmatn[wght].ttf), licensed under the [SIL Open Font License 1.1](fonts/OFL.txt).

## نام و معرفی

**نام پیشنهادی پروژه: VoidSec Toolkit**  
عنوان کامل: **VoidSec Toolkit — Red & Blue Team Tools**

رابط کاربری برای نمایش خوانا از اندازه‌های فشرده و فونت وزیرمتن استفاده می‌کند. در GitHub نیز از فونت و اندازهٔ پیش‌فرض Markdown استفاده شده تا README در موبایل و دسکتاپ یکدست بماند.
