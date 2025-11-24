# واجهة تسجيل الدخول (PyQt5)
"""
واجهة تسجيل الدخول
Login Window UI using PyQt5
"""

import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, QFrame
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon, QPixmap

from auth.auth_manager import AuthManager
from utils.db_connection import db
from ui.theme import AppTheme


class LoginWindow(QWidget):
    """نافذة تسجيل الدخول"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """تهيئة واجهة المستخدم"""
        self.setWindowTitle("🦷 نظام إدارة عيادة الأسنان - تسجيل الدخول")
        self.setMinimumSize(650, 850)
        self.resize(650, 850)
        
        # تعيين أيقونة النافذة
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'dental_icon.ico')
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        self.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {AppTheme.PRIMARY_BG}, 
                    stop:1 #181825);
                font-family: 'Segoe UI', 'Arial', sans-serif;
            }}
        """)
        
        # التخطيط الرئيسي
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(40, 40, 40, 40)
        
        # إطار تسجيل الدخول
        login_frame = QFrame()
        login_frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {AppTheme.CARD_BG},
                    stop:1 #242438);
                border: 2px solid {AppTheme.ACCENT_BLUE};
                border-radius: 25px;
            }}
        """)
        login_frame.setMinimumSize(550, 720)
        login_frame.setMaximumWidth(600)
        
        frame_layout = QVBoxLayout(login_frame)
        frame_layout.setSpacing(15)
        frame_layout.setContentsMargins(50, 50, 50, 50)
        
        # شعار العيادة - دائري
        logo_container = QWidget()
        logo_container.setFixedSize(140, 140)
        logo_container.setStyleSheet(f"""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {AppTheme.ACCENT_BLUE},
                stop:1 #7aa2f7);
            border-radius: 70px;
            border: 4px solid {AppTheme.PRIMARY_BG};
        """)
        
        logo_layout = QVBoxLayout(logo_container)
        logo_layout.setContentsMargins(0, 0, 0, 0)
        logo_layout.setAlignment(Qt.AlignCenter)
        
        logo_label = QLabel("🦷")
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setFont(QFont('Segoe UI', 55))
        logo_layout.addWidget(logo_label)
        
        logo_h_layout = QHBoxLayout()
        logo_h_layout.addStretch()
        logo_h_layout.addWidget(logo_container)
        logo_h_layout.addStretch()
        frame_layout.addLayout(logo_h_layout)
        frame_layout.addSpacing(10)
        
        # العنوان الرئيسي
        title_label = QLabel("نظام إدارة عيادة الأسنان")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont('Segoe UI', 22, QFont.Bold))
        title_label.setStyleSheet(f"""
            color: {AppTheme.ACCENT_BLUE};
            margin-top: 10px;
            margin-bottom: 5px;
        """)
        frame_layout.addWidget(title_label)
        
        # عنوان فرعي
        subtitle_label = QLabel("تسجيل الدخول")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setFont(QFont('Segoe UI', 15, QFont.Normal))
        subtitle_label.setStyleSheet(f"""
            color: {AppTheme.TEXT_SECONDARY};
            margin-bottom: 15px;
        """)
        frame_layout.addWidget(subtitle_label)
        
        # خط فاصل
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet(f"""
            background-color: {AppTheme.BORDER_COLOR};
            max-height: 2px;
            margin: 5px 30px 15px 30px;
        """)
        frame_layout.addWidget(separator)
        
        # حقل اسم المستخدم
        username_label = QLabel("اسم المستخدم")
        username_label.setFont(QFont('Segoe UI', 12, QFont.Bold))
        username_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY}; margin-top: 5px;")
        frame_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("أدخل اسم المستخدم")
        self.username_input.setFont(QFont('Segoe UI', 12))
        self.username_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 18px 20px;
                border: 2px solid {AppTheme.BORDER_COLOR};
                border-radius: 12px;
                background-color: {AppTheme.SECONDARY_BG};
                color: {AppTheme.TEXT_PRIMARY};
                font-size: 12pt;
            }}
            QLineEdit:focus {{
                border: 2px solid {AppTheme.ACCENT_BLUE};
                background-color: {AppTheme.PRIMARY_BG};
            }}
            QLineEdit:hover {{
                border: 2px solid {AppTheme.ACCENT_BLUE};
                background-color: {AppTheme.PRIMARY_BG};
            }}
        """)
        self.username_input.setFixedHeight(58)
        frame_layout.addWidget(self.username_input)
        frame_layout.addSpacing(10)
        
        # حقل كلمة المرور
        password_label = QLabel("كلمة المرور")
        password_label.setFont(QFont('Segoe UI', 12, QFont.Bold))
        password_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY}; margin-top: 5px;")
        frame_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("أدخل كلمة المرور")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFont(QFont('Segoe UI', 12))
        self.password_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 18px 20px;
                border: 2px solid {AppTheme.BORDER_COLOR};
                border-radius: 12px;
                background-color: {AppTheme.SECONDARY_BG};
                color: {AppTheme.TEXT_PRIMARY};
                font-size: 12pt;
            }}
            QLineEdit:focus {{
                border: 2px solid {AppTheme.ACCENT_BLUE};
                background-color: {AppTheme.PRIMARY_BG};
            }}
            QLineEdit:hover {{
                border: 2px solid {AppTheme.ACCENT_BLUE};
                background-color: {AppTheme.PRIMARY_BG};
            }}
        """)
        self.password_input.setFixedHeight(58)
        self.password_input.returnPressed.connect(self.handle_login)
        frame_layout.addWidget(self.password_input)
        frame_layout.addSpacing(15)
        
        # زر تسجيل الدخول
        login_button = QPushButton("تسجيل الدخول")
        login_button.setFont(QFont('Segoe UI', 14, QFont.Bold))
        login_button.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {AppTheme.ACCENT_BLUE},
                    stop:1 #7aa2f7);
                color: white;
                padding: 18px;
                border: none;
                border-radius: 12px;
                margin-top: 10px;
                font-size: 14pt;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #7aa2f7,
                    stop:1 {AppTheme.ACCENT_BLUE});
            }}
            QPushButton:pressed {{
                background-color: #6890e8;
            }}
        """)
        login_button.setFixedHeight(62)
        login_button.setCursor(Qt.PointingHandCursor)
        login_button.clicked.connect(self.handle_login)
        frame_layout.addWidget(login_button)
        
        frame_layout.addStretch()
        
        # إضافة الإطار إلى التخطيط الرئيسي
        main_layout.addWidget(login_frame)
        
        # معلومات التذييل
        footer_label = QLabel("Dental Clinic Management System v1.0 | © 2025")
        footer_label.setAlignment(Qt.AlignCenter)
        footer_label.setFont(QFont('Segoe UI', 10))
        footer_label.setStyleSheet(f"""
            color: {AppTheme.TEXT_SECONDARY};
            margin-top: 10px;
        """)
        main_layout.addWidget(footer_label)
        
        # معلومات المطور
        developer_label = QLabel("Developed by Engineer Sabry Mohamed")
        developer_label.setAlignment(Qt.AlignCenter)
        developer_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        developer_label.setStyleSheet(f"""
            color: {AppTheme.ACCENT_BLUE};
            margin-top: 5px;
            margin-bottom: 10px;
        """)
        main_layout.addWidget(developer_label)
        
        self.setLayout(main_layout)
        
        # وضع المؤشر في حقل اسم المستخدم
        self.username_input.setFocus()
    
    def handle_login(self):
        """معالجة عملية تسجيل الدخول"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self.show_error("خطأ", "يرجى إدخال اسم المستخدم وكلمة المرور")
            return
        
        # محاولة تسجيل الدخول
        success, user, message = AuthManager.authenticate(username, password)
        
        if success:
            print(f"✅ المستخدم: {user.full_name}")
            print(f"✅ الدور: {user.get_role_name_arabic()}")
            # فتح النافذة الرئيسية
            self.open_main_window()
        else:
            self.show_error("فشل تسجيل الدخول", message)
            self.password_input.clear()
            self.password_input.setFocus()
    
    def open_main_window(self):
        """فتح النافذة الرئيسية"""
        from ui.main_window import MainWindow
        self.main_window = MainWindow()
        self.main_window.show()
        self.close()
    
    def show_error(self, title, message):
        """عرض رسالة خطأ"""
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background-color: {AppTheme.CARD_BG};
            }}
            QLabel {{
                color: {AppTheme.TEXT_PRIMARY};
                font-size: 11pt;
                min-width: 300px;
            }}
            QPushButton {{
                background-color: {AppTheme.ACCENT_RED};
                color: white;
                padding: 10px 25px;
                border-radius: 8px;
                min-width: 80px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #e87090;
            }}
        """)
        msg.exec_()


def main():
    """نقطة بداية التطبيق"""
    # الاتصال بقاعدة البيانات
    if not db.connect():
        print("❌ فشل الاتصال بقاعدة البيانات")
        return
    
    # إنشاء التطبيق
    app = QApplication(sys.argv)
    
    # تطبيق الخط العربي
    font = QFont("Arial", 10)
    app.setFont(font)
    
    # إنشاء وعرض نافذة تسجيل الدخول
    login_window = LoginWindow()
    login_window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()