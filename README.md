# مكتبة adbutils_async للغة APL

مكتبة adbutils_async للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adbutils_async`.

## التثبيت

```
عمار مكتبة تحميل adbutils_async
```

أو من داخل مشروعك:

```apl
استورد adbutils_async
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adbutils_async`، فلازم تكون متسطبة:

```
pip install adbutils-async
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادبوتيلس_اسينك_ادب_كلينت` | `adbutils_async.AdbClient` | دالة |
| `ادبوتيلس_اسينك_ادب_كلينت_تزامن` | `adbutils_async.AdbClient.sync` | دالة |
| `ادبوتيلس_اسينك_ادب_كلينت_تكرار_ديفيك` | `adbutils_async.AdbClient.iter_device` | دالة |
| `ادبوتيلس_اسينك_ادب_كلينت_ديفيك` | `adbutils_async.AdbClient.device` | دالة |
| `ادبوتيلس_اسينك_ادب_كلينت_ديفيك_قائمة` | `adbutils_async.AdbClient.device_list` | دالة |
| `ادبوتيلس_اسينك_ادب_كلينت_قائمة` | `adbutils_async.AdbClient.list` | دالة |
| `ادبوتيلس_اسينك_يرورس_ادب_خطأ` | `adbutils_async.errors.AdbError` | دالة |
| `ادبوتيلس_اسينك_يرورس_ادب_كونيكتيون_خطأ` | `adbutils_async.errors.AdbConnectionError` | دالة |
| `ادبوتيلس_اسينك_يرورس_ادب_مهلة` | `adbutils_async.errors.AdbTimeout` | دالة |
| `ادبوتيلس_اسينك_يرورس_ادب_ينستال_خطأ` | `adbutils_async.errors.AdbInstallError` | دالة |
