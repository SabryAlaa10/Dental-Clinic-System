"""
صفحة الإعدادات
Settings Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QFrame, QPushButton, QLineEdit, QMessageBox,
                             QFormLayout, QGroupBox, QComboBox, QCheckBox,
                             QDialog, QDialogButtonBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from ui.theme import AppTheme
from utils.db_connection import db
from utils.password_hasher import PasswordHasher
from auth.session_manager import session
import shutil
import os
from datetime import datetime


class ChangePasswordDialog(QDialog):
    """نافذة تغيير كلمة المرور"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        self.setWindowTitle("تغيير كلمة المرور")
        self.setModal(True)
        self.setMinimumSize(450, 300)
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title = QLabel("🔒 تغيير كلمة المرور")
        title.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE};")
        layout.addWidget(title)
        
        # النموذج
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # كلمة المرور القديمة
        self.old_password = QLineEdit()
        self.old_password.setEchoMode(QLineEdit.Password)
        self.old_password.setMinimumHeight(40)
        self.old_password.setPlaceholderText("أدخل كلمة المرور الحالية")
        form_layout.addRow("كلمة المرور الحالية:", self.old_password)
        
        # كلمة المرور الجديدة
        self.new_password = QLineEdit()
        self.new_password.setEchoMode(QLineEdit.Password)
        self.new_password.setMinimumHeight(40)
        self.new_password.setPlaceholderText("أدخل كلمة المرور الجديدة")
        form_layout.addRow("كلمة المرور الجديدة:", self.new_password)
        
        # تأكيد كلمة المرور
        self.confirm_password = QLineEdit()
        self.confirm_password.setEchoMode(QLineEdit.Password)
        self.confirm_password.setMinimumHeight(40)
        self.confirm_password.setPlaceholderText("أعد إدخال كلمة المرور الجديدة")
        form_layout.addRow("تأكيد كلمة المرور:", self.confirm_password)
        
        layout.addLayout(form_layout)
        
        # الأزرار
        buttons_layout = QHBoxLayout()
        
        save_btn = QPushButton("💾 حفظ")
        save_btn.setMinimumHeight(40)
        save_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        save_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_GREEN};")
        save_btn.clicked.connect(self.change_password)
        save_btn.setCursor(Qt.PointingHandCursor)
        
        cancel_btn = QPushButton("❌ إلغاء")
        cancel_btn.setMinimumHeight(40)
        cancel_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        cancel_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setCursor(Qt.PointingHandCursor)
        
        buttons_layout.addWidget(save_btn)
        buttons_layout.addWidget(cancel_btn)
        
        layout.addLayout(buttons_layout)
        self.setLayout(layout)
    
    def change_password(self):
        """تغيير كلمة المرور"""
        old_pass = self.old_password.text()
        new_pass = self.new_password.text()
        confirm_pass = self.confirm_password.text()
        
        if not all([old_pass, new_pass, confirm_pass]):
            QMessageBox.warning(self, "خطأ", "يرجى ملء جميع الحقول")
            return
        
        if new_pass != confirm_pass:
            QMessageBox.warning(self, "خطأ", "كلمة المرور الجديدة غير متطابقة")
            return
        
        if len(new_pass) < 6:
            QMessageBox.warning(self, "خطأ", "كلمة المرور يجب أن تكون 6 أحرف على الأقل")
            return
        
        user = session.get_current_user()
        if not user:
            QMessageBox.critical(self, "خطأ", "لم يتم العثور على المستخدم")
            return
        
        # التحقق من كلمة المرور القديمة
        query = "SELECT password_hash FROM users WHERE user_id = ?"
        result = db.execute_query(query, (user.user_id,), fetch_one=True)
        
        if not result:
            QMessageBox.critical(self, "خطأ", "لم يتم العثور على المستخدم")
            return
        
        if not PasswordHasher.verify_password(old_pass, result['password_hash']):
            QMessageBox.warning(self, "خطأ", "كلمة المرور الحالية غير صحيحة")
            return
        
        # تحديث كلمة المرور
        new_hash = PasswordHasher.hash_password(new_pass)
        update_query = "UPDATE users SET password_hash = ? WHERE user_id = ?"
        db.execute_query(update_query, (new_hash, user.user_id))
        
        QMessageBox.information(self, "نجح", "تم تغيير كلمة المرور بنجاح ✅")
        self.accept()


class SettingsPage(QWidget):
    """صفحة الإعدادات"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title = QLabel("⚙️ الإعدادات")
        title.setFont(QFont('Segoe UI', 20, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        layout.addWidget(title)
        
        # معلومات المستخدم
        user_group = QGroupBox("👤 معلومات الحساب")
        user_group.setFont(QFont('Segoe UI', 12, QFont.Bold))
        user_layout = QVBoxLayout()
        user_layout.setSpacing(15)
        
        user = session.get_current_user()
        if user:
            info_layout = QFormLayout()
            info_layout.setSpacing(10)
            
            name_label = QLabel(user.full_name)
            name_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY}; font-weight: bold;")
            info_layout.addRow("الاسم:", name_label)
            
            username_label = QLabel(user.username)
            username_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
            info_layout.addRow("اسم المستخدم:", username_label)
            
            role_label = QLabel(user.get_role_name_arabic())
            role_label.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE};")
            info_layout.addRow("الصلاحية:", role_label)
            
            user_layout.addLayout(info_layout)
            
            # زر تغيير كلمة المرور
            change_pass_btn = QPushButton("🔒 تغيير كلمة المرور")
            change_pass_btn.setMinimumHeight(40)
            change_pass_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
            change_pass_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_BLUE};")
            change_pass_btn.clicked.connect(self.change_password)
            change_pass_btn.setCursor(Qt.PointingHandCursor)
            user_layout.addWidget(change_pass_btn)
        
        user_group.setLayout(user_layout)
        layout.addWidget(user_group)
        
        # إعدادات قاعدة البيانات
        db_group = QGroupBox("🗄️ قاعدة البيانات")
        db_group.setFont(QFont('Segoe UI', 12, QFont.Bold))
        db_layout = QVBoxLayout()
        db_layout.setSpacing(15)
        
        # معلومات قاعدة البيانات
        from config.database_config import databaseConfig
        db_info = QLabel(f"📁 الموقع: {databaseConfig.DB_PATH}")
        db_info.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        db_info.setWordWrap(True)
        db_layout.addWidget(db_info)
        
        # حجم قاعدة البيانات
        if os.path.exists(databaseConfig.DB_PATH):
            size = os.path.getsize(databaseConfig.DB_PATH) / 1024  # KB
            size_label = QLabel(f"💾 الحجم: {size:.2f} KB")
            size_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
            db_layout.addWidget(size_label)
        
        # أزرار الإجراءات
        actions_layout = QHBoxLayout()
        actions_layout.setSpacing(10)
        
        backup_btn = QPushButton("📦 نسخ احتياطي")
        backup_btn.setMinimumHeight(40)
        backup_btn.setFont(QFont('Segoe UI', 10, QFont.Bold))
        backup_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_GREEN};")
        backup_btn.clicked.connect(self.create_backup)
        backup_btn.setCursor(Qt.PointingHandCursor)
        
        optimize_btn = QPushButton("⚡ تحسين")
        optimize_btn.setMinimumHeight(40)
        optimize_btn.setFont(QFont('Segoe UI', 10, QFont.Bold))
        optimize_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_YELLOW};")
        optimize_btn.clicked.connect(self.optimize_database)
        optimize_btn.setCursor(Qt.PointingHandCursor)
        
        actions_layout.addWidget(backup_btn)
        actions_layout.addWidget(optimize_btn)
        
        db_layout.addLayout(actions_layout)
        db_group.setLayout(db_layout)
        layout.addWidget(db_group)
        
        # معلومات النظام
        system_group = QGroupBox("ℹ️ معلومات النظام")
        system_group.setFont(QFont('Segoe UI', 12, QFont.Bold))
        system_layout = QVBoxLayout()
        system_layout.setSpacing(10)
        
        version_label = QLabel("📌 الإصدار: 1.0.0")
        version_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        system_layout.addWidget(version_label)
        
        developed_label = QLabel("👨‍💻 Dental Clinic Management System")
        developed_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        system_layout.addWidget(developed_label)
        
        date_label = QLabel(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        date_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        system_layout.addWidget(date_label)
        
        system_group.setLayout(system_layout)
        layout.addWidget(system_group)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def change_password(self):
        """فتح نافذة تغيير كلمة المرور"""
        dialog = ChangePasswordDialog(self)
        dialog.exec_()
    
    def create_backup(self):
        """إنشاء نسخة احتياطية"""
        try:
            from config.database_config import databaseConfig
            
            if not os.path.exists(databaseConfig.DB_PATH):
                QMessageBox.warning(self, "خطأ", "قاعدة البيانات غير موجودة")
                return
            
            # إنشاء مجلد backups
            backup_dir = os.path.join(os.path.dirname(databaseConfig.DB_PATH), 'backups')
            os.makedirs(backup_dir, exist_ok=True)
            
            # اسم الملف
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_file = os.path.join(backup_dir, f'backup_{timestamp}.db')
            
            # نسخ الملف
            shutil.copy2(databaseConfig.DB_PATH, backup_file)
            
            # حفظ السجل في قاعدة البيانات
            user = session.get_current_user()
            size_mb = os.path.getsize(backup_file) / (1024 * 1024)
            
            query = """
                INSERT INTO backups (backup_filename, backup_path, backup_date, size_mb, created_by)
                VALUES (?, ?, ?, ?, ?)
            """
            db.execute_query(query, (
                os.path.basename(backup_file),
                backup_file,
                datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                size_mb,
                user.user_id if user else None
            ))
            
            QMessageBox.information(
                self,
                "نجح",
                f"تم إنشاء النسخة الاحتياطية بنجاح ✅\n\nالموقع:\n{backup_file}"
            )
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل إنشاء النسخة الاحتياطية:\n{str(e)}")
    
    def optimize_database(self):
        """تحسين قاعدة البيانات"""
        try:
            # تنفيذ VACUUM لتحسين قاعدة البيانات
            conn = db.get_connection()
            conn.execute("VACUUM")
            conn.execute("ANALYZE")
            
            QMessageBox.information(self, "نجح", "تم تحسين قاعدة البيانات بنجاح ✅")
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحسين قاعدة البيانات:\n{str(e)}")
