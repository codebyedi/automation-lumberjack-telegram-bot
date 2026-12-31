<div dir="rtl">

# ربات بازی LumberJack تلگرام

رباتی مبتنی بر بینایی ماشین که بازی **LumberJack** (`@gamebot`) را از روی تصویر صفحه می‌خواند و خودکار بازی می‌کند. به کد بازی یا ترافیک شبکه دست نمی‌زند.

[English](README.md)

## نصب

</div>

```bash
git clone https://github.com/CodeByEdi/automation-lumberjack-telegram-bot.git
cd lumberjack-telegram-bot
pip install -r requirements.txt
```

<div dir="rtl">

## اجرا

بازی را در تلگرام وب باز کنید، دستور را اجرا کنید و سپس Play را بزنید. توقف با `ESC`.

</div>

```bash
python -m lumberjack classic --target 500
python -m lumberjack turbo --target 1000
```

<div dir="rtl">

- **حالت classic:** بعد از هر ضربه نتیجه را بررسی می‌کند. در اجرای واقعی با `--speed 0 --stable 20` به امتیاز ۴۲۰ رسید.
- **حالت turbo (آزمایشی):** شاخه‌های بعدی را به خاطر می‌سپارد و سرعت را با نوار زمان تنظیم می‌کند. فعلاً فقط در شبیه‌ساز تست شده است.

فهرست کامل گزینه‌ها در [README انگلیسی](README.md) آمده است.

## توجه

این پروژه آموزشی است. امتیازها در جدول گروه ثبت می‌شوند؛ آن را در چت خصوصی یا آزمایشی اجرا کنید.

## توسعه‌دهنده

**CodeByEdi**

</div>
