# مكتبة outlier_utils للغة APL

مكتبة outliers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `outliers`.

## التثبيت

```
عمار مكتبة تحميل outlier_utils
```

أو من داخل مشروعك:

```apl
استورد outliers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `outliers`، فلازم تكون متسطبة:

```
pip install outlier-utils
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 17، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتليرس_سميرنوف_جروبس_أدنى_تيست` | `outliers.smirnov_grubbs.min_test` | دالة |
| `اوتليرس_سميرنوف_جروبس_أدنى_تيست_اوتليرس` | `outliers.smirnov_grubbs.min_test_outliers` | دالة |
| `اوتليرس_سميرنوف_جروبس_أدنى_تيست_ينديسيس` | `outliers.smirnov_grubbs.min_test_indices` | دالة |
| `اوتليرس_سميرنوف_جروبس_أدنى_قيمة_جروبس_تيست` | `outliers.smirnov_grubbs.MinValueGrubbsTest` | دالة |
| `اوتليرس_سميرنوف_جروبس_أقصى_تيست` | `outliers.smirnov_grubbs.max_test` | دالة |
| `اوتليرس_سميرنوف_جروبس_أقصى_تيست_اوتليرس` | `outliers.smirnov_grubbs.max_test_outliers` | دالة |
| `اوتليرس_سميرنوف_جروبس_أقصى_تيست_ينديسيس` | `outliers.smirnov_grubbs.max_test_indices` | دالة |
| `اوتليرس_سميرنوف_جروبس_أقصى_قيمة_جروبس_تيست` | `outliers.smirnov_grubbs.MaxValueGrubbsTest` | دالة |
| `اوتليرس_سميرنوف_جروبس_اوتبوت_نوع` | `outliers.smirnov_grubbs.OutputType` | دالة |
| `اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست` | `outliers.smirnov_grubbs.two_sided_test` | دالة |
| `اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست_اوتليرس` | `outliers.smirnov_grubbs.two_sided_test_outliers` | دالة |
| `اوتليرس_سميرنوف_جروبس_تو_سيديد_تيست_ينديسيس` | `outliers.smirnov_grubbs.two_sided_test_indices` | دالة |
| `اوتليرس_سميرنوف_جروبس_تو_سيديد_جروبس_تيست` | `outliers.smirnov_grubbs.TwoSidedGrubbsTest` | دالة |
| `اوتليرس_سميرنوف_جروبس_تيست` | `outliers.smirnov_grubbs.test` | دالة |
| `اوتليرس_سميرنوف_جروبس_جروبس_تيست` | `outliers.smirnov_grubbs.GrubbsTest` | دالة |
| `اوتليرس_سميرنوف_جروبس_جروبس_تيست_شغّل` | `outliers.smirnov_grubbs.GrubbsTest.run` | دالة |
| `اوتليرس_سميرنوف_جروبس_واحد_سيديد_جروبس_تيست` | `outliers.smirnov_grubbs.OneSidedGrubbsTest` | دالة |
| `اوتليرس_سميرنوف_جروبس_افتراضي_ALPHA` | `outliers.smirnov_grubbs.DEFAULT_ALPHA` | ثابت |
| `اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_DATA` | `outliers.smirnov_grubbs.OutputType.DATA` | ثابت |
| `اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_اوتليرس` | `outliers.smirnov_grubbs.OutputType.OUTLIERS` | ثابت |
| `اوتليرس_سميرنوف_جروبس_اوتبوت_نوع_ينديسيس` | `outliers.smirnov_grubbs.OutputType.INDICES` | ثابت |
