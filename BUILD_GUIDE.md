# 🚀 دليل تحويل التطبيق إلى ملف تنفيذي (.exe)
## Build Desktop Application Guide

---

## 📋 الخطوات المطلوبة

### 1️⃣ التأكد من تثبيت جميع المتطلبات

```powershell
# تثبيت المكتبات الأساسية
pip install -r requirements.txt

# أو التثبيت اليدوي
pip install PyQt5 bcrypt pyinstaller
```

---

### 2️⃣ تشغيل سكريبت البناء

```powershell
# تشغيل أداة البناء التلقائية
python build_exe.py
```

**ماذا يفعل السكريبت؟**
- ✅ يتحقق من تثبيت PyInstaller
- ✅ يُنشئ ملف .exe واحد متكامل
- ✅ يضيف جميع المكتبات المطلوبة
- ✅ ينشئ ملف README للمستخدمين
- ✅ يحفظ النتيجة في مجلد `dist/`

---

### 3️⃣ البناء اليدوي (اختياري)

إذا أردت التحكم الكامل في عملية البناء:

```powershell
pyinstaller --name=DentalClinic --windowed --onefile --clean --hidden-import=PyQt5.QtCore --hidden-import=PyQt5.QtGui --hidden-import=PyQt5.QtWidgets --hidden-import=bcrypt --hidden-import=sqlite3 main.py
```

**شرح الخيارات:**
- `--name=DentalClinic` - اسم الملف التنفيذي
- `--windowed` - بدون نافذة console (واجهة رسومية فقط)
- `--onefile` - ملف .exe واحد متكامل
- `--clean` - تنظيف الملفات المؤقتة
- `--hidden-import` - إضافة المكتبات المخفية

---

### 4️⃣ إضافة أيقونة مخصصة (اختياري)

1. ضع ملف الأيقونة `icon.ico` في مجلد `resources/`
2. أعد تشغيل `build_exe.py`

أو يدوياً:
```powershell
pyinstaller --name=DentalClinic --windowed --onefile --icon=resources/icon.ico main.py
```

---

## 📦 النتيجة النهائية

بعد البناء بنجاح، ستجد:

```
dental-clinic-system/
├── dist/
│   ├── DentalClinic.exe       ← الملف التنفيذي الرئيسي
│   └── README.txt             ← دليل للمستخدمين
├── build/                     ← ملفات مؤقتة (يمكن حذفها)
└── DentalClinic.spec          ← ملف التكوين (يمكن حذفه)
```

---

## 🎯 اختبار التطبيق

1. انتقل إلى مجلد `dist/`
2. انقر نقراً مزدوجاً على `DentalClinic.exe`
3. يجب أن يعمل التطبيق مباشرة!

**بيانات تسجيل الدخول:**
```
اسم المستخدم: admin
كلمة المرور: admin123
```

---

## 📤 التوزيع

### ما الذي يحتاجه المستخدم النهائي؟

#### الملفات المطلوبة:
```
📁 DentalClinic/
├── DentalClinic.exe          ← الملف التنفيذي
├── README.txt                ← تعليمات الاستخدام
└── USER_GUIDE.md            ← الدليل الشامل (اختياري)
```

#### متطلبات النظام:
- ✅ Windows 10 أو أحدث
- ✅ 2 GB RAM على الأقل
- ✅ 100 MB مساحة فارغة
- ❌ **لا يحتاج** Python
- ❌ **لا يحتاج** أي مكتبات

---

## 🐛 حل المشاكل

### المشكلة: PyInstaller غير مثبت
**الحل:**
```powershell
pip install pyinstaller
```

### المشكلة: خطأ "ModuleNotFoundError"
**الحل:** أضف المكتبة المفقودة:
```powershell
pyinstaller --hidden-import=اسم_المكتبة main.py
```

### المشكلة: الملف التنفيذي كبير جداً
**الحل:** استخدم `--onedir` بدلاً من `--onefile`:
```powershell
pyinstaller --name=DentalClinic --windowed --onedir main.py
```

### المشكلة: لا يعمل على أجهزة أخرى
**الحل:**
- تأكد من بناء التطبيق على نفس نظام التشغيل المستهدف
- Windows .exe يعمل فقط على Windows

---

## ⚡ نصائح للأداء الأفضل

### تقليل حجم الملف:
```powershell
# استخدام UPX لضغط الملف التنفيذي
pip install upx
pyinstaller --name=DentalClinic --windowed --onefile --upx-dir=C:\path\to\upx main.py
```

### إضافة بيانات وصفية:
```powershell
# معلومات الإصدار والشركة
pyinstaller --name=DentalClinic --windowed --onefile --version-file=version.txt main.py
```

---

## 📝 ملاحظات مهمة

1. **قاعدة البيانات:**
   - قاعدة البيانات تُنشأ تلقائياً في مجلد `database/`
   - يجب أن يكون هذا المجلد في نفس مكان الـ .exe

2. **النسخ الاحتياطية:**
   - تُحفظ في `database/backups/`
   - تأكد من عمل نسخ احتياطي دوري

3. **الصلاحيات:**
   - قد يحتاج المستخدم لتشغيل البرنامج كمسؤول
   - خاصة في Windows 10/11

4. **Windows Defender:**
   - قد يعتبر الملف التنفيذي مشبوهاً (False Positive)
   - أضف استثناء في Windows Defender

---

## 🎨 تخصيص إضافي

### تغيير اسم الشركة:
عدّل ملف `build_exe.py` وأضف:
```python
cmd.append("--version-file=version.txt")
```

### إنشاء ملف `version.txt`:
```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Your Company'),
        StringStruct(u'FileDescription', u'Dental Clinic Management System'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'DentalClinic'),
        StringStruct(u'LegalCopyright', u'Copyright 2025'),
        StringStruct(u'OriginalFilename', u'DentalClinic.exe'),
        StringStruct(u'ProductName', u'Dental Clinic System'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ]
    ),
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)
```

---

## ✅ قائمة التحقق النهائية

قبل التوزيع، تأكد من:

- [ ] التطبيق يعمل بشكل صحيح على جهازك
- [ ] اختبرت جميع الميزات (تسجيل دخول، مرضى، مواعيد، إلخ)
- [ ] قاعدة البيانات تُنشأ تلقائياً
- [ ] النسخ الاحتياطي يعمل
- [ ] تغيير كلمة المرور يعمل
- [ ] الملف التنفيذي بحجم معقول
- [ ] أرفقت ملف USER_GUIDE.md
- [ ] اختبرت على جهاز آخر (بدون Python)

---

## 🎉 تم بنجاح!

الآن لديك تطبيق سطح مكتب احترافي جاهز للتوزيع! 🚀

لمزيد من المعلومات:
- [PyInstaller Documentation](https://pyinstaller.org)
- [دليل المستخدم](USER_GUIDE.md)

---

**© 2025 Dental Clinic Management System**
