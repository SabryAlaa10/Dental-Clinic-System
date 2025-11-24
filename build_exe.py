# -*- coding: utf-8 -*-
"""
Dental Clinic Management System - Desktop Application Builder
Build script to convert the Python application to a standalone .exe file
"""

import os
import sys
import subprocess
from pathlib import Path

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        print("✓ PyInstaller is installed")
        return True
    except ImportError:
        print("✗ PyInstaller is not installed")
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller installed successfully")
        return True

def create_icon():
    """Create a simple icon file if it doesn't exist"""
    icon_path = Path("resources/icon.ico")
    
    if not icon_path.exists():
        print("⚠ No icon file found. The .exe will use the default icon.")
        print("  To add a custom icon, place 'icon.ico' in the 'resources' folder.")
        return None
    
    print(f"✓ Icon file found: {icon_path}")
    return str(icon_path)

def build_exe():
    """Build the executable using PyInstaller"""
    print("\n" + "="*60)
    print("Building Dental Clinic Management System")
    print("="*60 + "\n")
    
    # Check PyInstaller
    if not check_pyinstaller():
        print("✗ Failed to install PyInstaller")
        return False
    
    # Check icon
    icon_path = create_icon()
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--name=DentalClinic",
        "--windowed",  # No console window
        "--onefile",   # Single executable
        "--clean",     # Clean cache
    ]
    
    # Add icon if available
    if icon_path:
        cmd.append(f"--icon={icon_path}")
    
    # Add hidden imports
    hidden_imports = [
        "PyQt5.QtCore",
        "PyQt5.QtGui",
        "PyQt5.QtWidgets",
        "bcrypt",
        "sqlite3",
    ]
    
    for imp in hidden_imports:
        cmd.append(f"--hidden-import={imp}")
    
    # Add data files
    data_files = [
        ("database/database_schema.sql", "database"),
    ]
    
    for src, dst in data_files:
        if os.path.exists(src):
            cmd.append(f"--add-data={src};{dst}")
    
    # Main file
    cmd.append("main.py")
    
    print("\nBuilding executable with the following command:")
    print(" ".join(cmd))
    print("\nThis may take a few minutes...\n")
    
    try:
        # Run PyInstaller
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        
        print("\n" + "="*60)
        print("✓ Build completed successfully!")
        print("="*60)
        print(f"\nExecutable location: dist/DentalClinic.exe")
        print("\nYou can now distribute the .exe file to users.")
        print("The .exe file is standalone and doesn't require Python installation.")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print("\n" + "="*60)
        print("✗ Build failed!")
        print("="*60)
        print(f"\nError: {e}")
        if e.output:
            print(f"\nOutput:\n{e.output}")
        return False

def create_installer_readme():
    """Create a README for the distributed application"""
    readme_content = """# Dental Clinic Management System

## تثبيت وتشغيل البرنامج

### طريقة التشغيل:
1. انقر نقراً مزدوجاً على ملف `DentalClinic.exe`
2. البرنامج سيبدأ مباشرة بدون الحاجة لتثبيت Python

### تسجيل الدخول الأول:
```
اسم المستخدم: admin
كلمة المرور: admin123
```

⚠️ **مهم:** قم بتغيير كلمة المرور فوراً من الإعدادات!

### متطلبات النظام:
- Windows 10 أو أحدث
- 2 GB RAM على الأقل
- 100 MB مساحة فارغة

### ملاحظات:
- قاعدة البيانات تُنشأ تلقائياً في مجلد `database`
- احتفظ بنسخ احتياطية من مجلد `database` بانتظام
- لا تحذف مجلد `database` أثناء عمل البرنامج

### المشاكل الشائعة:

#### البرنامج لا يفتح:
- تأكد من أن لديك صلاحيات تشغيل البرنامج
- شغّل البرنامج كمسؤول (Run as Administrator)
- أعد تشغيل الكمبيوتر

#### رسالة خطأ عند الفتح:
- تأكد من عدم وجود نسخة أخرى تعمل
- تحقق من أن مجلد `database` موجود

### للمزيد من المعلومات:
راجع ملف `USER_GUIDE.md` للحصول على دليل استخدام شامل.

---
© 2025 Dental Clinic Management System
"""
    
    with open("dist/README.txt", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("✓ README file created in dist folder")

def main():
    """Main build function"""
    print("Dental Clinic Management System - Build Tool")
    print("=" * 60)
    
    # Change to project directory
    os.chdir(Path(__file__).parent)
    
    # Build the executable
    if build_exe():
        create_installer_readme()
        print("\n✓ All done! Your application is ready for distribution.")
        print("\nNext steps:")
        print("1. Test the .exe file in the 'dist' folder")
        print("2. Copy the entire 'dist' folder to distribute")
        print("3. Include the USER_GUIDE.md file for users")
    else:
        print("\n✗ Build failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
