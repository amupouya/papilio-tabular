<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-light.webp" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
  <p>خواندن و نوشتن تایپ‌دار Excel، CSV، TSV و JSON Lines برای برنامه‌های ماژولار پایتون</p>
  <p>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/CHANGELOG.md"><img alt="نسخهٔ مخزن 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2051DF"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="نسخهٔ منتشرشده در PyPI" src="https://img.shields.io/pypi/v/papilio-tabular?color=2051DF"></a>
    <a href="https://github.com/amupouya/papilio-tabular/actions/workflows/ci.yml"><img alt="وضعیت CI روی main" src="https://github.com/amupouya/papilio-tabular/actions/workflows/ci.yml/badge.svg?branch=main&amp;event=push"></a>
    <a href="https://t.me/papilio_framework"><img alt="کانال تلگرام Papilio" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="پایتون 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/LICENSE"><img alt="مجوز MIT" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/docs/README.md">مستندات</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/releases">انتشارها</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/README.md">English</a>
  </p>
</div>

برای Excel از شیت و قالب، برای CSV و TSV از رکوردهای تخت، و برای JSONL از
رکوردهای تودرتو و خواندن خط‌به‌خط استفاده کنید. هر فرمت افزونهٔ مستقل دارد
و به پروژه‌های دیگر Papilio وابسته نیست.

برای اجرای نمونهٔ JSONL، بسته را با افزونهٔ `jsonl` نصب کنید.

```sh
python -m pip install 'papilio-tabular[jsonl]'
```

[نمونهٔ قابل اجرا](README.md#quickstart) یک رکورد
تودرتو را می‌نویسد و مقدار `{'ok': 2}` را بعد از خواندن چاپ می‌کند.

- [راهنمای Excel](https://github.com/amupouya/papilio-tabular/blob/main/docs/excel.md)
- [راهنمای CSV و TSV](https://github.com/amupouya/papilio-tabular/blob/main/docs/delimited.md)
- [راهنمای JSONL](https://github.com/amupouya/papilio-tabular/blob/main/docs/jsonl.md)

[مجوز MIT](https://github.com/amupouya/papilio-tabular/blob/main/LICENSE)
