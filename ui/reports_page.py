"""
صفحة التقارير والإحصائيات
Reports & Statistics Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QFrame, QGridLayout, QComboBox, QDateEdit,
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from ui.theme import AppTheme
from utils.db_connection import db
from datetime import datetime


class StatCard(QFrame):
    """كارت إحصائي"""
    
    def __init__(self, title, value, icon="📊", color=None, subtitle=""):
        super().__init__()
        self.setFrameShape(QFrame.StyledPanel)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {AppTheme.CARD_BG};
                border: 2px solid {AppTheme.BORDER_COLOR};
                border-radius: 12px;
                padding: 20px;
            }}
            QFrame:hover {{
                border: 2px solid {color or AppTheme.ACCENT_BLUE};
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(8)
        
        # الأيقونة والقيمة
        top_layout = QHBoxLayout()
        
        icon_label = QLabel(icon)
        icon_label.setFont(QFont('Segoe UI Emoji', 24))
        top_layout.addWidget(icon_label)
        
        top_layout.addStretch()
        
        value_label = QLabel(str(value))
        value_label.setFont(QFont('Segoe UI', 24, QFont.Bold))
        value_label.setAlignment(Qt.AlignRight)
        value_label.setStyleSheet(f"color: {color or AppTheme.ACCENT_BLUE};")
        top_layout.addWidget(value_label)
        
        layout.addLayout(top_layout)
        
        # العنوان
        title_label = QLabel(title)
        title_label.setFont(QFont('Segoe UI', 11, QFont.Bold))
        title_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        layout.addWidget(title_label)
        
        # العنوان الفرعي
        if subtitle:
            subtitle_label = QLabel(subtitle)
            subtitle_label.setFont(QFont('Segoe UI', 9))
            subtitle_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
            layout.addWidget(subtitle_label)
        
        self.setLayout(layout)
        self.setMinimumHeight(120)


class ReportsPage(QWidget):
    """صفحة التقارير والإحصائيات"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_reports()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان والفلاتر
        header_layout = QHBoxLayout()
        
        title = QLabel("📊 التقارير والإحصائيات")
        title.setFont(QFont('Segoe UI', 20, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE};")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # فلتر الفترة
        period_label = QLabel("الفترة:")
        period_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        header_layout.addWidget(period_label)
        
        self.period_combo = QComboBox()
        self.period_combo.addItems(["اليوم", "هذا الأسبوع", "هذا الشهر", "هذه السنة", "الكل"])
        self.period_combo.setCurrentText("هذا الشهر")
        self.period_combo.setMinimumHeight(35)
        self.period_combo.currentTextChanged.connect(self.load_reports)
        header_layout.addWidget(self.period_combo)
        
        # زر تحديث
        refresh_btn = QPushButton("🔄 تحديث")
        refresh_btn.setMinimumHeight(35)
        refresh_btn.setFont(QFont('Segoe UI', 10, QFont.Bold))
        refresh_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_BLUE};")
        refresh_btn.clicked.connect(self.load_reports)
        refresh_btn.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(refresh_btn)
        
        layout.addLayout(header_layout)
        
        # الإحصائيات الرئيسية
        stats_grid = QGridLayout()
        stats_grid.setSpacing(15)
        
        # سيتم تحديثها في load_reports
        self.total_patients_card = StatCard("إجمالي المرضى", "0", "👥", AppTheme.ACCENT_GREEN)
        self.total_appointments_card = StatCard("المواعيد", "0", "📅", AppTheme.ACCENT_PURPLE)
        self.total_revenue_card = StatCard("الإيرادات", "0 ج.م", "💰", AppTheme.ACCENT_YELLOW)
        self.total_services_card = StatCard("الخدمات المقدمة", "0", "💊", AppTheme.ACCENT_TEAL)
        
        stats_grid.addWidget(self.total_patients_card, 0, 0)
        stats_grid.addWidget(self.total_appointments_card, 0, 1)
        stats_grid.addWidget(self.total_revenue_card, 0, 2)
        stats_grid.addWidget(self.total_services_card, 0, 3)
        
        layout.addLayout(stats_grid)
        
        # تقرير تفصيلي
        report_label = QLabel("📋 تقرير تفصيلي - أعلى العلاجات")
        report_label.setFont(QFont('Segoe UI', 14, QFont.Bold))
        report_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        layout.addWidget(report_label)
        
        # جدول العلاجات الأكثر استخداماً
        self.treatments_table = QTableWidget()
        self.treatments_table.setColumnCount(4)
        self.treatments_table.setHorizontalHeaderLabels([
            "العلاج", "عدد المرات", "إجمالي الإيرادات", "متوسط السعر"
        ])
        self.treatments_table.setAlternatingRowColors(True)
        self.treatments_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.treatments_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.treatments_table.verticalHeader().setVisible(False)
        self.treatments_table.setMaximumHeight(250)
        
        header = self.treatments_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        
        layout.addWidget(self.treatments_table)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def get_date_filter(self):
        """الحصول على فلتر التاريخ حسب الفترة المختارة"""
        period = self.period_combo.currentText()
        
        if period == "اليوم":
            return "date('now')"
        elif period == "هذا الأسبوع":
            return "date('now', '-7 days')"
        elif period == "هذا الشهر":
            return "date('now', 'start of month')"
        elif period == "هذه السنة":
            return "date('now', 'start of year')"
        else:
            return "date('2000-01-01')"  # الكل
    
    def load_reports(self):
        """تحميل التقارير والإحصائيات"""
        date_filter = self.get_date_filter()
        
        # إجمالي المرضى
        patients_query = f"SELECT COUNT(*) as count FROM patients WHERE is_active = 1 AND created_at >= {date_filter}"
        patients_result = db.execute_query(patients_query, fetch_one=True)
        total_patients = patients_result['count'] if patients_result else 0
        
        # إجمالي المواعيد
        appointments_query = f"SELECT COUNT(*) as count FROM appointments WHERE appointment_date >= {date_filter}"
        appointments_result = db.execute_query(appointments_query, fetch_one=True)
        total_appointments = appointments_result['count'] if appointments_result else 0
        
        # إجمالي الإيرادات
        revenue_query = f"SELECT SUM(amount) as total FROM payments WHERE payment_date >= {date_filter}"
        revenue_result = db.execute_query(revenue_query, fetch_one=True)
        total_revenue = revenue_result['total'] if revenue_result and revenue_result['total'] else 0
        
        # إجمالي الخدمات
        services_query = f"SELECT COUNT(*) as count FROM services WHERE service_date >= {date_filter}"
        services_result = db.execute_query(services_query, fetch_one=True)
        total_services = services_result['count'] if services_result else 0
        
        # تحديث الكروت
        self.update_stat_card(self.total_patients_card, str(total_patients), f"منذ {self.period_combo.currentText()}")
        self.update_stat_card(self.total_appointments_card, str(total_appointments), f"منذ {self.period_combo.currentText()}")
        self.update_stat_card(self.total_revenue_card, f"{total_revenue:,.0f} ج.م", f"منذ {self.period_combo.currentText()}")
        self.update_stat_card(self.total_services_card, str(total_services), f"منذ {self.period_combo.currentText()}")
        
        # تحميل تقرير العلاجات
        self.load_treatments_report(date_filter)
    
    def update_stat_card(self, card, value, subtitle):
        """تحديث قيمة الكارت"""
        # الحصول على label القيمة (العنصر الثاني في الـ top_layout)
        top_layout = card.layout().itemAt(0).layout()
        value_label = top_layout.itemAt(2).widget()
        value_label.setText(value)
        
        # تحديث الـ subtitle
        if card.layout().count() > 2:
            subtitle_label = card.layout().itemAt(2).widget()
            subtitle_label.setText(subtitle)
    
    def load_treatments_report(self, date_filter):
        """تحميل تقرير العلاجات الأكثر استخداماً"""
        query = f"""
            SELECT 
                t.treatment_name,
                COUNT(s.service_id) as count,
                SUM(s.total_price) as total_revenue,
                AVG(s.unit_price) as avg_price
            FROM services s
            JOIN treatments t ON s.treatment_id = t.treatment_id
            WHERE s.service_date >= {date_filter}
            GROUP BY t.treatment_id, t.treatment_name
            ORDER BY count DESC
            LIMIT 10
        """
        
        treatments = db.execute_query(query, fetch_all=True)
        
        self.treatments_table.setRowCount(0)
        
        if treatments:
            for row_num, treatment in enumerate(treatments):
                self.treatments_table.insertRow(row_num)
                
                self.treatments_table.setItem(row_num, 0, QTableWidgetItem(treatment['treatment_name']))
                self.treatments_table.setItem(row_num, 1, QTableWidgetItem(str(treatment['count'])))
                self.treatments_table.setItem(row_num, 2, QTableWidgetItem(f"{treatment['total_revenue']:,.2f} ج.م"))
                self.treatments_table.setItem(row_num, 3, QTableWidgetItem(f"{treatment['avg_price']:,.2f} ج.م"))
