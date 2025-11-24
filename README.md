# 🦷 Dental Clinic Management System

<div align="center">

![Dental Clinic](assets/dental_icon.png)

**نظام إدارة عيادة الأسنان الاحترافي**

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15-green.svg)](https://pypi.org/project/PyQt5/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue.svg)](https://www.sqlite.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)

</div>

---

## 📋 نظرة عامة | Overview

**نظام إدارة عيادة الأسنان** هو تطبيق سطح مكتب شامل مصمم لتبسيط عمليات عيادات الأسنان. مبني بـ Python و PyQt5 مع واجهة داكنة حديثة ودعم كامل للغة العربية.

**Dental Clinic Management System** is a comprehensive desktop application designed to streamline dental clinic operations. Built with Python and PyQt5, featuring a modern dark theme with full Arabic language support.

---

## ✨ المميزات | Features

### 👥 إدارة المرضى | Patient Management
- إضافة وتعديل وحذف سجلات المرضى
- البحث بالاسم أو رقم الهاتف
- تتبع التاريخ الطبي
- سجلات العلاج

### 📅 جدولة المواعيد | Appointment Scheduling
- عرض تقويم تفاعلي
- إدارة الوقت
- تتبع الحالة (مجدول، مكتمل، ملغي)
- إشعارات المرضى

### 💊 إدارة الخدمات | Services Management
- 10 علاجات أسنان محملة مسبقاً
- إعدادات السعر والمدة
- إضافة خدمات مخصصة
- تتبع شعبية الخدمة

### 💳 نظام الفواتير | Billing System
- طرق دفع متعددة (نقدي، بطاقة ائتمان، تأمين، تحويل بنكي)
- إنشاء الفواتير
- سجل الدفع
- تصفية حسب التاريخ

### 📊 التقارير والتحليلات | Reports & Analytics
- تقارير يومية/أسبوعية/شهرية/سنوية
- إحصائيات الإيرادات
- تحليل أفضل العلاجات
- بيانات قابلة للتصدير

### ⚙️ الإعدادات | Settings
- إدارة كلمة المرور
- نسخ احتياطي واستعادة قاعدة البيانات
- تحسين النظام
- إدارة المستخدمين

### 🎯 لوحة المعلومات | Dashboard
- إحصائيات في الوقت الفعلي
- مخططات ورسوم بيانية
- المواعيد القادمة
- نظرة عامة على الإيرادات

---

## 💻 التثبيت | Installation

### الخيار 1: ملف تنفيذي جاهز (موصى به) | Pre-built Executable

1. قم بتحميل `DentalClinic.exe` من مجلد `dist/`
2. انقر نقراً مزدوجاً للتشغيل
3. سجل الدخول باستخدام بيانات الاعتماد الافتراضية:
   - اسم المستخدم: `admin`
   - كلمة المرور: `admin123`

### الخيار 2: تشغيل من المصدر | Run from Source

#### المتطلبات | Prerequisites
- Python 3.12 أو أحدث
- pip لإدارة الحزم

#### الخطوات | Steps

```bash
# استنساخ المستودع | Clone the repository
git clone https://github.com/YOUR_USERNAME/dental-clinic-system.git
cd dental-clinic-system

# تثبيت المتطلبات | Install dependencies
pip install -r requirements.txt

# تشغيل التطبيق | Run the application
python main.py
```

---

## 📦 التبعيات | Dependencies

```
PyQt5==5.15.10
bcrypt==4.0.1
Pillow==10.3.0
```

---

## 🎨 التصميم | Design

### نظام الألوان (Catppuccin Mocha)

| اللون | الكود | الاستخدام |
|-------|------|----------|
| خلفية | `#1e1e2e` | الخلفية الأساسية |
| بطاقة | `#313244` | البطاقات واللوحات |
| أزرق | `#89b4fa` | الأزرار والروابط |
| أحمر | `#f38ba8` | الأخطاء والتحذيرات |
| أخضر | `#a6e3a1` | رسائل النجاح |
| نص أساسي | `#cdd6f4` | النص الرئيسي |

---

## 🏗️ هيكل المشروع | Project Structure

```
dental-clinic-system/
├── 📁 auth/                  # وحدات المصادقة
│   ├── auth_manager.py       # تسجيل الدخول والمصادقة
│   └── session_manager.py    # جلسات المستخدم
├── 📁 config/                # التكوين
│   └── database_config.py    # إعدادات قاعدة البيانات
├── 📁 database/              # ملفات قاعدة البيانات
│   ├── dental_clinic.db      # قاعدة بيانات SQLite
│   └── database_schema.sql   # تعريف المخطط
├── 📁 models/                # نماذج البيانات
│   └── user_model.py         # نموذج المستخدم
├── 📁 ui/                    # واجهة المستخدم
│   ├── login_window.py       # شاشة تسجيل الدخول
│   ├── main_window.py        # التطبيق الرئيسي
│   ├── patients_page.py      # إدارة المرضى
│   ├── appointments_page.py  # المواعيد
│   ├── services_page.py      # الخدمات
│   ├── billing_page.py       # الفواتير
│   ├── reports_page.py       # التقارير
│   ├── settings_page.py      # الإعدادات
│   └── theme.py              # سمة واجهة المستخدم
├── 📁 utils/                 # الأدوات المساعدة
│   ├── db_connection.py      # اتصال قاعدة البيانات
│   └── password_hasher.py    # أدوات كلمة المرور
├── 📁 assets/                # الموارد
│   ├── dental_icon.ico       # أيقونة التطبيق
│   └── dental_icon.png       # أيقونة PNG
├── 📁 dist/                  # الملف التنفيذي
│   └── DentalClinic.exe      # التطبيق المستقل
├── 📄 main.py                # نقطة الدخول
├── 📄 requirements.txt       # متطلبات Python
├── 📄 DentalClinic.spec      # تكوين PyInstaller
└── 📄 README.md              # هذا الملف
```

---

## 🔧 البناء من المصدر | Building from Source

### إنشاء ملف تنفيذي | Create Executable

```bash
# تثبيت PyInstaller
pip install pyinstaller

# بناء التطبيق
pyinstaller --clean --noconfirm DentalClinic.spec

# ستجد الملف التنفيذي في مجلد dist/
```

### إنشاء أيقونة مخصصة | Create Custom Icon

```bash
# تشغيل منشئ الأيقونات
python create_icon.py

# سيتم إنشاء الأيقونة في assets/dental_icon.ico
```

---

## 📚 التوثيق | Documentation

- 📖 [دليل المستخدم](USER_GUIDE.md) - دليل شامل بالعربية
- 🔧 [دليل البناء](BUILD_GUIDE.md) - تعليمات البناء
- 👨‍💻 [دليل المطور](DEVELOPER_GUIDE.md) - إرشادات التطوير
- 📋 [ملاحظات الإصدار](RELEASE_NOTES.md) - سجل الإصدارات

---

## 🔒 الأمان | Security

- 🔐 تشفير كلمات المرور باستخدام Bcrypt
- 👤 مصادقة المستخدم
- 🔑 إدارة الجلسات
- 🛡️ وصول قائم على الأدوار

---

## 🤝 المساهمة | Contributing

المساهمات مرحب بها! لا تتردد في تقديم Pull Request.

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📝 الترخيص | License

هذا المشروع مرخص بموجب ترخيص MIT - راجع ملف [LICENSE](LICENSE) للحصول على التفاصيل.

This project is licensed under the MIT License.

---

## 👨‍💻 المطور | Developer

**المهندس صبري محمد | Engineer Sabry Mohamed**

---

## 🙏 شكر وتقدير | Acknowledgments

- **PyQt5** - إطار عمل واجهة المستخدم
- **Catppuccin** - إلهام نظام الألوان
- **Python Community** - نظام بيئي رائع

---

## 📞 الدعم | Support

إذا واجهت أي مشاكل أو كان لديك أسئلة:

1. راجع [دليل المستخدم](USER_GUIDE.md)
2. ابحث في [المشاكل](../../issues)
3. أنشئ مشكلة جديدة إذا لزم الأمر

---

<div align="center">

**⭐ ضع نجمة على هذا المستودع إذا وجدته مفيداً!**

**Star this repo if you find it helpful!**

**صنع بـ ❤️ بواسطة المهندس صبري محمد**

**Made with ❤️ by Engineer Sabry Mohamed**

**© 2025 Dental Clinic Management System - All Rights Reserved**

</div>

