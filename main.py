"""
نظام إدارة عيادة الأسنان
نقطة بداية التطبيق
"""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont, QIcon
from ui.login_window import LoginWindow
from utils.db_connection import db


def main():
    """نقطة بداية تشغيل التطبيق"""
    
    print("=" * 50)
    print("🦷 نظام إدارة عيادة الأسنان")
    print("=" * 50)
    
    # الاتصال بقاعدة البيانات
    print("\n🔌 جاري الاتصال بقاعدة البيانات...")
    if not db.connect():
        print("❌ فشل الاتصال بقاعدة البيانات!")
        print("⚠️ تأكد من:")
        print("   1. تشغيل MySQL Server")
        print("   2. إنشاء قاعدة البيانات 'dental_clinic'")
        print("   3. صحة بيانات الاتصال في config/database_config.py")
        return
    
    print("✅ تم الاتصال بقاعدة البيانات بنجاح\n")
    
    # إنشاء تطبيق PyQt5
    app = QApplication(sys.argv)
    
    # تعيين أيقونة التطبيق
    icon_path = os.path.join(os.path.dirname(__file__), 'assets', 'dental_icon.ico')
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))
    
    # تطبيق الخط العربي
    font = QFont("Arial", 10)
    app.setFont(font)
    
    # إنشاء وعرض نافذة تسجيل الدخول
    login_window = LoginWindow()
    login_window.show()
    
    # تشغيل التطبيق
    exit_code = app.exec_()
    
    # إغلاق الاتصال بقاعدة البيانات عند الخروج
    db.close()
    
    print("\n👋 تم إغلاق التطبيق")
    sys.exit(exit_code)


if __name__ == '__main__':
    main()

