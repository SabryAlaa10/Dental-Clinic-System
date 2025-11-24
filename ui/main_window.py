"""
الواجهة الرئيسية للتطبيق - Dashboard
Main Application Window
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QFrame, QStackedWidget,
                             QScrollArea, QGridLayout, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon
from ui.theme import AppTheme
from auth.session_manager import session
from ui.patients_page import PatientsPage
from ui.appointments_page import AppointmentsPage
from ui.services_page import ServicesPage
from ui.billing_page import BillingPage
from ui.reports_page import ReportsPage
from ui.settings_page import SettingsPage


class DashboardCard(QFrame):
    """كارت إحصائي في الداشبورد"""
    
    def __init__(self, title, value, icon_text="📊", color=None):
        super().__init__()
        self.setFrameShape(QFrame.StyledPanel)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {AppTheme.CARD_BG};
                border: 2px solid {AppTheme.BORDER_COLOR};
                border-radius: 12px;
                padding: 15px;
            }}
            QFrame:hover {{
                border: 2px solid {color or AppTheme.ACCENT_BLUE};
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # الأيقونة
        icon_label = QLabel(icon_text)
        icon_label.setFont(QFont('Segoe UI Emoji', 32))
        icon_label.setAlignment(Qt.AlignCenter)
        
        # القيمة
        value_label = QLabel(str(value))
        value_label.setFont(QFont('Segoe UI', 28, QFont.Bold))
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet(f"color: {color or AppTheme.ACCENT_BLUE};")
        
        # العنوان
        title_label = QLabel(title)
        title_label.setFont(QFont('Segoe UI', 11))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        
        layout.addWidget(icon_label)
        layout.addWidget(value_label)
        layout.addWidget(title_label)
        
        self.setLayout(layout)
        self.setMinimumHeight(150)


class MainWindow(QMainWindow):
    """النافذة الرئيسية للتطبيق"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🦷 نظام إدارة عيادة الأسنان - Dental Clinic Management System")
        self.setGeometry(100, 100, 1400, 800)
        
        # تطبيق الثيم
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        # إعداد الواجهة
        self.setup_ui()
        
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        
        # الويدجت الرئيسي
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # التخطيط الرئيسي
        main_layout = QHBoxLayout()
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # الشريط الجانبي
        sidebar = self.create_sidebar()
        
        # منطقة المحتوى
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet(f"background-color: {AppTheme.PRIMARY_BG};")
        
        # إضافة الصفحات
        self.dashboard_page = self.create_dashboard_page()
        self.patients_page = PatientsPage()  # صفحة المرضى
        self.appointments_page = AppointmentsPage()  # صفحة المواعيد
        self.services_page = ServicesPage()  # صفحة الخدمات والعلاجات
        self.billing_page = BillingPage()  # صفحة الفواتير والمدفوعات
        self.reports_page = ReportsPage()  # صفحة التقارير
        self.settings_page = SettingsPage()  # صفحة الإعدادات
        
        self.content_stack.addWidget(self.dashboard_page)
        self.content_stack.addWidget(self.patients_page)
        self.content_stack.addWidget(self.appointments_page)
        self.content_stack.addWidget(self.services_page)
        self.content_stack.addWidget(self.billing_page)
        self.content_stack.addWidget(self.reports_page)
        self.content_stack.addWidget(self.settings_page)
        
        # إضافة للتخطيط
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.content_stack, 1)
        
        main_widget.setLayout(main_layout)
        
    def create_sidebar(self):
        """إنشاء الشريط الجانبي"""
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet(f"""
            QFrame {{
                background-color: {AppTheme.SECONDARY_BG};
                border-right: 2px solid {AppTheme.BORDER_COLOR};
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(5)
        layout.setContentsMargins(10, 20, 10, 20)
        
        # شعار التطبيق
        logo_label = QLabel("🦷 عيادة الأسنان")
        logo_label.setFont(QFont('Segoe UI', 16, QFont.Bold))
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet(f"""
            color: {AppTheme.ACCENT_BLUE};
            padding: 20px;
            background-color: {AppTheme.CARD_BG};
            border-radius: 10px;
            margin-bottom: 10px;
        """)
        layout.addWidget(logo_label)
        
        # معلومات المستخدم
        user = session.get_current_user()
        if user:
            user_frame = QFrame()
            user_frame.setStyleSheet(f"""
                background-color: {AppTheme.CARD_BG};
                border-radius: 8px;
                padding: 10px;
            """)
            user_layout = QVBoxLayout()
            
            name_label = QLabel(f"👤 {user.full_name}")
            name_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
            name_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
            
            role_label = QLabel(f"الصلاحية: {user.role}")
            role_label.setFont(QFont('Segoe UI', 9))
            role_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
            
            user_layout.addWidget(name_label)
            user_layout.addWidget(role_label)
            user_frame.setLayout(user_layout)
            layout.addWidget(user_frame)
        
        layout.addSpacing(20)
        
        # أزرار القائمة
        menu_items = [
            ("🏠 الرئيسية", 0, AppTheme.ACCENT_BLUE),
            ("👥 المرضى", 1, AppTheme.ACCENT_GREEN),
            ("📅 المواعيد", 2, AppTheme.ACCENT_PURPLE),
            ("💊 الخدمات", 3, AppTheme.ACCENT_TEAL),
            ("💰 الفواتير", 4, AppTheme.ACCENT_YELLOW),
            ("📊 التقارير", 5, AppTheme.ACCENT_RED),
            ("⚙️ الإعدادات", 6, AppTheme.TEXT_SECONDARY),
        ]
        
        self.menu_buttons = []
        for text, index, color in menu_items:
            btn = QPushButton(text)
            btn.setFont(QFont('Segoe UI', 11))
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(f"""
                QPushButton {{
                    text-align: left;
                    padding: 15px 20px;
                    border: none;
                    border-radius: 8px;
                    background-color: transparent;
                    color: {AppTheme.TEXT_PRIMARY};
                }}
                QPushButton:hover {{
                    background-color: {AppTheme.HOVER_BG};
                }}
                QPushButton:pressed {{
                    background-color: {color};
                }}
            """)
            btn.clicked.connect(lambda checked, i=index: self.switch_page(i))
            layout.addWidget(btn)
            self.menu_buttons.append((btn, color))
        
        layout.addStretch()
        
        # زر تسجيل الخروج
        logout_btn = QPushButton("🚪 تسجيل الخروج")
        logout_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        logout_btn.setCursor(Qt.PointingHandCursor)
        logout_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {AppTheme.ACCENT_RED};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 15px;
            }}
            QPushButton:hover {{
                background-color: #e87090;
            }}
        """)
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        sidebar.setLayout(layout)
        return sidebar
    
    def create_dashboard_page(self):
        """إنشاء صفحة الداشبورد"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title = QLabel("📊 لوحة التحكم - Dashboard")
        title.setProperty("class", "title")
        title.setFont(QFont('Segoe UI', 24, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE}; margin-bottom: 10px;")
        layout.addWidget(title)
        
        # التاريخ والوقت
        from datetime import datetime
        date_label = QLabel(f"📅 {datetime.now().strftime('%A, %d %B %Y')}")
        date_label.setFont(QFont('Segoe UI', 11))
        date_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY}; margin-bottom: 20px;")
        layout.addWidget(date_label)
        
        # الإحصائيات
        stats_layout = QGridLayout()
        stats_layout.setSpacing(20)
        
        # جلب الإحصائيات من قاعدة البيانات
        from utils.db_connection import db
        
        # عدد المرضى
        patients_count = db.execute_query("SELECT COUNT(*) as count FROM patients WHERE is_active = 1", fetch_one=True)
        patients_card = DashboardCard(
            "إجمالي المرضى",
            patients_count['count'] if patients_count else 0,
            "👥",
            AppTheme.ACCENT_GREEN
        )
        
        # عدد المواعيد اليوم
        appointments_count = db.execute_query(
            "SELECT COUNT(*) as count FROM appointments WHERE appointment_date = date('now') AND status = 'محجوز'",
            fetch_one=True
        )
        appointments_card = DashboardCard(
            "مواعيد اليوم",
            appointments_count['count'] if appointments_count else 0,
            "📅",
            AppTheme.ACCENT_PURPLE
        )
        
        # عدد العلاجات
        treatments_count = db.execute_query("SELECT COUNT(*) as count FROM treatments WHERE is_active = 1", fetch_one=True)
        treatments_card = DashboardCard(
            "العلاجات المتاحة",
            treatments_count['count'] if treatments_count else 0,
            "💊",
            AppTheme.ACCENT_TEAL
        )
        
        # الإيرادات الشهرية
        revenue = db.execute_query(
            "SELECT SUM(amount) as total FROM payments WHERE strftime('%Y-%m', payment_date) = strftime('%Y-%m', 'now')",
            fetch_one=True
        )
        revenue_card = DashboardCard(
            "إيرادات الشهر",
            f"{revenue['total'] if revenue and revenue['total'] else 0:.0f} ج.م",
            "💰",
            AppTheme.ACCENT_YELLOW
        )
        
        stats_layout.addWidget(patients_card, 0, 0)
        stats_layout.addWidget(appointments_card, 0, 1)
        stats_layout.addWidget(treatments_card, 0, 2)
        stats_layout.addWidget(revenue_card, 0, 3)
        
        layout.addLayout(stats_layout)
        
        # أزرار الإجراءات السريعة
        quick_actions = QFrame()
        quick_actions.setStyleSheet(f"""
            QFrame {{
                background-color: {AppTheme.CARD_BG};
                border: 2px solid {AppTheme.BORDER_COLOR};
                border-radius: 12px;
                padding: 20px;
            }}
        """)
        qa_layout = QVBoxLayout()
        
        qa_title = QLabel("⚡ إجراءات سريعة")
        qa_title.setFont(QFont('Segoe UI', 14, QFont.Bold))
        qa_title.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE};")
        qa_layout.addWidget(qa_title)
        
        qa_buttons_layout = QHBoxLayout()
        qa_buttons_layout.setSpacing(15)
        
        # أزرار الإجراءات
        actions = [
            ("➕ مريض جديد", AppTheme.ACCENT_GREEN, lambda: self.switch_page(1)),
            ("📅 موعد جديد", AppTheme.ACCENT_PURPLE, lambda: self.switch_page(2)),
            ("💊 خدمة جديدة", AppTheme.ACCENT_TEAL, lambda: self.switch_page(3)),
            ("💰 فاتورة جديدة", AppTheme.ACCENT_YELLOW, lambda: self.switch_page(4)),
        ]
        
        for text, color, action in actions:
            btn = QPushButton(text)
            btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
            btn.setCursor(Qt.PointingHandCursor)
            btn.setMinimumHeight(50)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: {AppTheme.PRIMARY_BG};
                    border: none;
                    border-radius: 8px;
                    padding: 15px;
                }}
                QPushButton:hover {{
                    background-color: {AppTheme.HOVER_BG};
                    color: {AppTheme.TEXT_PRIMARY};
                }}
            """)
            btn.clicked.connect(action)
            qa_buttons_layout.addWidget(btn)
        
        qa_layout.addLayout(qa_buttons_layout)
        quick_actions.setLayout(qa_layout)
        layout.addWidget(quick_actions)
        
        layout.addStretch()
        page.setLayout(layout)
        return page
    
    def create_placeholder_page(self, title, page_type):
        """إنشاء صفحة مؤقتة"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        label = QLabel(f"{title}\n\n🚧 قيد التطوير 🚧")
        label.setFont(QFont('Segoe UI', 20, QFont.Bold))
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        
        layout.addWidget(label)
        page.setLayout(layout)
        return page
    
    def switch_page(self, index):
        """التبديل بين الصفحات"""
        self.content_stack.setCurrentIndex(index)
        
        # تحديث ألوان الأزرار
        for i, (btn, color) in enumerate(self.menu_buttons):
            if i == index:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        text-align: left;
                        padding: 15px 20px;
                        border: none;
                        border-radius: 8px;
                        background-color: {color};
                        color: {AppTheme.PRIMARY_BG};
                        font-weight: bold;
                    }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        text-align: left;
                        padding: 15px 20px;
                        border: none;
                        border-radius: 8px;
                        background-color: transparent;
                        color: {AppTheme.TEXT_PRIMARY};
                    }}
                    QPushButton:hover {{
                        background-color: {AppTheme.HOVER_BG};
                    }}
                """)
    
    def logout(self):
        """تسجيل الخروج"""
        reply = QMessageBox.question(
            self,
            'تأكيد تسجيل الخروج',
            'هل أنت متأكد من تسجيل الخروج؟',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            from auth.auth_manager import AuthManager
            AuthManager.logout()
            self.close()
            
            # فتح نافذة تسجيل الدخول
            from ui.login_window import LoginWindow
            self.login_window = LoginWindow()
            self.login_window.show()
