<div align="center">

<img src="assets/readme-cyber-header.svg" alt="VoidSec Toolkit — red and blue cyber circuit header" width="100%" />

<img src="assets/voidsec-tools-logo.png" alt="VoidSec shield logo" width="88" />

# VoidSec Toolkit

### Red & Blue Team Tools

**A compact Windows toolkit for cybersecurity learning and local defensive checks.**

[![Windows x64](https://img.shields.io/badge/Windows-x64-252a35?style=flat-square&logo=windows&logoColor=white)](#windows-app) [![Python](https://img.shields.io/badge/Python-3.10%2B-252a35?style=flat-square&logo=python&logoColor=white)](#run-from-source) [![Persian%20%2B%20English](https://img.shields.io/badge/Persian-English-252a35?style=flat-square)](#language--زبان) [![Offline first](https://img.shields.io/badge/Offline-first-252a35?style=flat-square)](#privacy-and-local-processing)

[English](#english) · [فارسی](#فارسی) · [Features](#features) · [Quick start](#quick-start)

</div>

---

<a id="english"></a>

## English

VoidSec Toolkit brings a searchable Red Team study catalog and practical Blue Team utilities into one bilingual desktop app. The interface starts in Persian with a dark theme. Switch the language and theme without restarting.

### Features

| Area | What you can do |
|:--|:--|
| **Red Team — study reference** | Browse educational tool notes, categories, short Persian and English descriptions, use cases, prerequisites, and official documentation links. Red Team entries are references only: the app does not run attack commands or scan targets. |
| **Blue Team — local checks** | Calculate a selected file's SHA-256 and optionally compare it with a reference hash. Open a CSV or JSON log, filter its rows, and export the filtered result. Selected files are processed on this computer. |
| **Global search** | Search names, descriptions, categories, and tags across both teams. Filter by All, Red, or Blue and optionally show favorites only. Persian Yeh/Kaf forms and half-spaces are normalized. |
| **Personal settings** | Change Persian/English, dark/light theme, and reduced motion. Favorites and preferences persist between runs. |
| **Offline-first use** | Catalog and preferences are local. External documentation, Telegram, or other links open only when you click them. |

### Quick start

#### Windows app

1. Download the ZIP from the project's Releases or from the person who shared this build.
2. Extract the entire archive.
3. Open `App/VoidSec Toolkit.exe`. Keep the adjacent `_internal` folder beside the EXE; it contains the bundled runtime and app resources.
4. No separate Python or .NET installation is needed to run the packaged app.

#### Run from source

For source use, install Python 3.10 or later with Tkinter, then run from the `Source` folder:

```powershell
py .\voidsec_tools.py
```

#### Rebuild the portable Windows version

Use Windows PowerShell from the `Source` folder:

```powershell
powershell -ExecutionPolicy Bypass -File .\build_windows.ps1
```

The build script installs PyInstaller and creates `dist/VoidSec Toolkit/`. Keep the complete output folder together when moving or sharing it. This is a folder-based portable build and includes its runtime files.

### Using the app

1. **Home:** use the global search field, open a team section, or jump to favorites.
2. **Search:** type a name, Persian or English description, category, or tag. Use `Ctrl+K` to focus the field. Narrow results with the team filter and favorites toggle; clear filters if no results match.
3. **Red Team Tools:** open a card to read its purpose, use case, prerequisites, and official documentation link. Documentation opens in your browser only after you click it.
4. **Blue Team Tools:** select a file for SHA-256 comparison, or load a CSV/JSON log. Filter the rows and export only the filtered result to a location you choose.
5. **Favorites and settings:** mark cards to find them later. Change language, theme, or reduced-motion behavior; your choices are saved automatically.

### Local tools and file handling

- **SHA-256:** the selected file is read locally. The app displays its computed digest and, when provided, whether it matches the reference value.
- **CSV/JSON logs:** choose the input file yourself. Filtering and viewing happen locally; export writes the filtered rows only when you choose a destination.
- The app does not upload selected files or log contents.
- Preferences are stored in `%APPDATA%\VoidSec\settings.json`.
- The catalog is loaded from `Data/tools.json`.

### Project structure

```text
Source/
├── voidsec_tools.py              # Tkinter desktop application
├── Data/tools.json               # Offline Red/Blue tool catalog
├── assets/
│   ├── voidsec-tools-logo.png    # Original user-supplied logo
│   ├── voidsec-tools-logo-ui.png # High-quality small UI rendering
│   ├── voidsec.ico               # Windows app/window icon
│   └── readme-cyber-header.svg   # README red/blue circuit artwork
├── fonts/
│   ├── Vazirmatn[wght].ttf       # Bundled Persian typeface
│   └── OFL.txt                   # SIL Open Font License 1.1
└── build_windows.ps1             # Portable Windows build script
```

### Privacy and local processing

The catalog is read from the application folder. Selected files stay on the device; nothing is sent to a service. Network activity occurs only after you choose to open an external link in your browser.

### Responsible use

This project is a learning reference and a set of local defensive utilities. Red Team entries do not execute commands, launch attack tools, or scan a target. Use security knowledge responsibly and follow the laws and policies that apply to you.

### Design and font license

The app uses the supplied VoidSec shield as its brand image and Windows icon. Persian text uses the bundled Vazirmatn font under the [SIL Open Font License 1.1](fonts/OFL.txt). The project README uses a compact GitHub-native layout so it stays readable on desktop and mobile.

---

<a id="فارسی"></a>

## راهنمای فارسی

**VoidSec Toolkit** یک برنامهٔ دسکتاپ ویندوز برای یادگیری امنیت و انجام چند بررسی دفاعی محلی است. کاتالوگ آموزشی تیم قرمز و ابزارهای واقعی تیم آبی را در یک محیط دوزبانه کنار هم قرار می‌دهد. برنامه به‌صورت پیش‌فرض با زبان فارسی و تم تیره باز می‌شود؛ زبان و تم را می‌توانی بدون بستن برنامه عوض کنی.

### قابلیت‌ها

| بخش | کاربرد |
|:--|:--|
| **تیم قرمز — مرجع مطالعه** | توضیح آموزشی ابزارها، دسته‌بندی، شرح کوتاه فارسی و انگلیسی، کاربرد، پیش‌نیازها و لینک مستندات رسمی. این بخش فقط برای مطالعه است؛ برنامه فرمان تهاجمی اجرا نمی‌کند و هدفی را اسکن نمی‌کند. |
| **تیم آبی — بررسی محلی** | محاسبهٔ SHA-256 فایل انتخابی و مقایسهٔ اختیاری با هش مرجع. بازکردن لاگ CSV یا JSON، فیلتر ردیف‌ها و خروجی گرفتن از نتیجهٔ فیلترشده. پردازش فایل‌ها فقط روی همین دستگاه انجام می‌شود. |
| **جست‌وجوی سراسری** | جست‌وجو در نام، توضیح، دسته و برچسب هر دو تیم؛ فیلتر همه/قرمز/آبی و نمایش علاقه‌مندی‌ها. «ی/ي»، «ک/ك» و فاصله/نیم‌فاصله در جست‌وجوی فارسی یکسان‌سازی می‌شوند. |
| **تنظیمات شخصی** | تغییر زبان فارسی/انگلیسی، تم تاریک/روشن و کاهش حرکت. علاقه‌مندی‌ها و تنظیمات برای اجرای بعدی ذخیره می‌شوند. |
| **استفادهٔ آفلاین‌محور** | کاتالوگ و تنظیمات محلی‌اند. لینک مستندات، تلگرام یا سایر لینک‌های بیرونی فقط با کلیک خودت در مرورگر باز می‌شوند. |

### شروع سریع

#### اجرای نسخهٔ آمادهٔ ویندوز

۱. فایل ZIP پروژه را دریافت و کامل استخراج کن.

۲. فایل `App/VoidSec Toolkit.exe` را اجرا کن.

۳. پوشهٔ `_internal` را کنار EXE نگه دار؛ فایل‌های زمان‌اجرا و منابع برنامه در آن هستند.

برای اجرای نسخهٔ بسته‌بندی‌شده نصب جداگانهٔ Python یا .NET لازم نیست.

#### اجرا از سورس

برای اجرای سورس، Python نسخهٔ ۳.۱۰ یا جدیدتر را همراه Tkinter نصب کن؛ سپس در پوشهٔ `Source` اجرا کن:

```powershell
py .\voidsec_tools.py
```

#### ساخت نسخهٔ قابل‌حمل ویندوز

در Windows PowerShell و از پوشهٔ `Source` اجرا کن:

```powershell
powershell -ExecutionPolicy Bypass -File .\build_windows.ps1
```

اسکریپت ساخت، PyInstaller را نصب و پوشهٔ `dist/VoidSec Toolkit/` را تولید می‌کند. برای جابه‌جایی یا اشتراک‌گذاری، کل پوشهٔ خروجی را کنار هم نگه دار؛ نسخهٔ قابل‌حمل به فایل‌های زمان‌اجرای داخل آن وابسته است.

### راهنمای استفاده

۱. **خانه:** از کادر جست‌وجوی سراسری استفاده کن، وارد یکی از بخش‌های تیم قرمز و آبی شو، یا علاقه‌مندی‌ها را باز کن.

۲. **جست‌وجو:** نام، توضیح فارسی یا انگلیسی، دسته یا برچسب را بنویس. با `Ctrl+K` مستقیماً کادر جست‌وجو را فعال کن. با فیلتر تیم و گزینهٔ علاقه‌مندی‌ها نتایج را محدود کن؛ اگر نتیجه‌ای نبود، فیلترها را پاک کن.

۳. **ابزارهای تیم قرمز:** کارت را باز کن و هدف آموزشی، کاربرد، پیش‌نیازها و مستندات رسمی را بخوان. مرورگر فقط وقتی باز می‌شود که روی لینک مستندات کلیک کنی.

۴. **ابزارهای تیم آبی:** برای هش، فایل را انتخاب کن تا SHA-256 محاسبه و در صورت واردکردن هش مرجع مقایسه شود. برای لاگ، CSV یا JSON را باز کن، ردیف‌ها را فیلتر و در صورت نیاز نتیجهٔ فیلترشده را در مسیر دلخواه ذخیره کن.

۵. **علاقه‌مندی‌ها و تنظیمات:** کارت‌ها را نشان‌گذاری کن تا بعداً راحت پیدایشان کنی. زبان، تم یا کاهش حرکت را تغییر بده؛ برنامه انتخاب‌ها را خودکار ذخیره می‌کند.

### پردازش فایل و حریم خصوصی

- فایل انتخابی برای محاسبهٔ SHA-256 فقط به‌صورت محلی خوانده می‌شود.
- نمایش و فیلتر لاگ CSV/JSON روی دستگاه انجام می‌شود. خروجی فقط با انتخاب خودت و در مسیر مشخص‌شده ذخیره می‌شود.
- برنامه فایل‌ها یا محتوای لاگ را بارگذاری نمی‌کند.
- تنظیمات در `%APPDATA%\VoidSec\settings.json` و کاتالوگ در `Data/tools.json` قرار دارد.

### ساختار پروژه

```text
Source/
├── voidsec_tools.py              # برنامهٔ دسکتاپ Tkinter
├── Data/tools.json               # کاتالوگ آفلاین ابزارها
├── assets/                       # لوگو، آیکون و تصویر سربرگ README
├── fonts/Vazirmatn[wght].ttf     # فونت وزیرمتن
├── fonts/OFL.txt                 # مجوز SIL Open Font License 1.1
└── build_windows.ps1             # اسکریپت ساخت ویندوز
```

### استفادهٔ مسئولانه

این پروژه مرجع آموزشی و مجموعه‌ای از ابزارهای دفاعی محلی است. موردهای تیم قرمز فرمان اجرا نمی‌کنند، ابزار حمله را راه نمی‌اندازند و هدفی را اسکن نمی‌کنند. دانش امنیت را مسئولانه و طبق قوانین و مجوزهای مربوط به کار ببر.

### طراحی و مجوز فونت

لوگوی سپر VoidSec که خودت فرستادی برای تصویر برنامه و آیکون ویندوز استفاده می‌شود. فونت فارسی Vazirmatn همراه پروژه است و تحت مجوز [SIL Open Font License 1.1](fonts/OFL.txt) ارائه شده.

---

<div align="center">

**Learn ethically · Build responsibly · Stay curious**

[Telegram channel](https://t.me/VoidSec79) · [Telegram bot](https://t.me/VoidSec79_Bot) · [GitHub profile](https://github.com/ZeroTrace79)

</div>
