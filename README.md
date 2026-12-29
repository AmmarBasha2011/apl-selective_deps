Last updated: 2026-12-17

# مكتبة selective_deps للغة APL

مكتبة selective_deps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `selective_deps`.

## التثبيت

```
عمار مكتبة تحميل selective_deps
```

أو من داخل مشروعك:

```apl
استورد selective_deps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `selective_deps`، فلازم تكون متسطبة:

```
pip install selective-deps
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 12، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيليكتيف_ديبس_بارسير_بارس_مانيفيست` | `selective_deps.parser.parse_manifest` | دالة |
| `سيليكتيف_ديبس_بارسير_ديبيندينسي_ديكلاراتيون_خطأ` | `selective_deps.parser.DependencyDeclarationError` | دالة |
| `سيليكتيف_ديبس_بارسير_طابق_ينبوتس` | `selective_deps.parser.match_inputs` | دالة |
| `سيليكتيف_ديبس_بارسير_مانيفيست_يدجيس` | `selective_deps.parser.manifest_edges` | دالة |
| `سيليكتيف_ديبس_بارسير_هل_ديكلاراتيون` | `selective_deps.parser.is_declaration` | دالة |
| `سيليكتيف_ديبس_ديبيندينسي_يدجيس` | `selective_deps.dependency_edges` | دالة |
| `سيليكتيف_ديبس_كروديد_سيديكارس` | `selective_deps.crowded_sidecars` | دالة |
| `سيليكتيف_ديبس_موديلس_ديبيندينسي_مانيفيست` | `selective_deps.models.DependencyManifest` | دالة |
| `سيليكتيف_ديبس_موديلس_ديبيندينسي_ينبوتس` | `selective_deps.models.DependencyInputs` | دالة |
| `سيليكتيف_ديبس_موديلس_كونتينتس_نود` | `selective_deps.models.contents_node` | دالة |
| `سيليكتيف_ديبس_موديلس_مانيفيست_ديبيندينسي_رول` | `selective_deps.models.ManifestDependencyRule` | دالة |
| `سيليكتيف_ديبس_موديلس_ملف_من` | `selective_deps.models.file_of` | دالة |
| `سيليكتيف_ديبس_بارسير_STEM` | `selective_deps.parser.STEM` | ثابت |
| `سيليكتيف_ديبس_بارسير_ديريكتوري_مانيفيست` | `selective_deps.parser.DIRECTORY_MANIFEST` | ثابت |
| `سيليكتيف_ديبس_بارسير_سيديكار_سوفيكس` | `selective_deps.parser.SIDECAR_SUFFIX` | ثابت |
| `سيليكتيف_ديبس_ديريكتوري_مانيفيست` | `selective_deps.DIRECTORY_MANIFEST` | ثابت |
| `سيليكتيف_ديبس_سيديكار_سوفيكس` | `selective_deps.SIDECAR_SUFFIX` | ثابت |
| `سيليكتيف_ديبس_كونتينتس_بريفيكس` | `selective_deps.CONTENTS_PREFIX` | ثابت |
| `سيليكتيف_ديبس_موديلس_كونتينتس_بريفيكس` | `selective_deps.models.CONTENTS_PREFIX` | ثابت |
