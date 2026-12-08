<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-light.webp" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
  <p>خواندن و نوشتن تایپ‌دار Excel، CSV، TSV و JSON Lines برای پایتون</p>
  <p><a href="https://github.com/amupouya/papilio-tabular/blob/main/docs/README.md">مستندات</a> · <a href="https://github.com/amupouya/papilio-tabular/blob/main/CHANGELOG.md">تغییرات</a> · <a href="https://github.com/amupouya/papilio-tabular/blob/main/README.md">English</a></p>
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
