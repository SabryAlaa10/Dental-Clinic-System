"""
صفحة الفواتير والمدفوعات
Billing & Payments Management Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QTableWidget, QTableWidgetItem, QDialog,
                             QFormLayout, QComboBox, QDoubleSpinBox, QDateEdit,
                             QMessageBox, QHeaderView, QTextEdit, QLineEdit,
                             QCheckBox, QSpinBox)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from PyQt5.QtPrintSupport import QPrinter, QPrintDialog
from PyQt5.QtGui import QTextDocument
from ui.theme import AppTheme
from utils.db_connection import db
from auth.session_manager import session
from datetime import datetime


class PaymentDialog(QDialog):
    """نافذة تسجيل دفعة جديدة"""
    
    def __init__(self, parent=None, service_id=None):
        super().__init__(parent)
        self.service_id = service_id
        self.setup_ui()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        self.setWindowTitle("💰 تسجيل دفعة جديدة")
        self.setModal(True)
        self.setMinimumSize(500, 450)
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title = QLabel("💰 تسجيل دفعة جديدة")
        title.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_YELLOW};")
        layout.addWidget(title)
        
        # النموذج
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        # اختيار المريض
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumHeight(40)
        self.load_patients()
        form_layout.addRow("المريض *:", self.patient_combo)
        
        # المبلغ
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0, 999999)
        self.amount_input.setSuffix(" ج.م")
        self.amount_input.setMinimumHeight(40)
        form_layout.addRow("المبلغ *:", self.amount_input)
        
        # طريقة الدفع
        self.payment_method_combo = QComboBox()
        self.payment_method_combo.addItems(["نقدي", "بطاقة", "تحويل", "آجل"])
        self.payment_method_combo.setMinimumHeight(40)
        form_layout.addRow("طريقة الدفع *:", self.payment_method_combo)
        
        # التاريخ
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        self.date_input.setMinimumHeight(40)
        form_layout.addRow("التاريخ:", self.date_input)
        
        # رقم الإيصال
        self.receipt_input = QLineEdit()
        self.receipt_input.setPlaceholderText("اختياري")
        self.receipt_input.setMinimumHeight(40)
        form_layout.addRow("رقم الإيصال:", self.receipt_input)
        
        # ملاحظات
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("ملاحظات إضافية...")
        self.notes_input.setMaximumHeight(80)
        form_layout.addRow("ملاحظات:", self.notes_input)
        
        layout.addLayout(form_layout)
        
        # الأزرار
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        save_btn = QPushButton("💾 حفظ")
        save_btn.setMinimumHeight(45)
        save_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        save_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_GREEN};")
        save_btn.clicked.connect(self.save_payment)
        save_btn.setCursor(Qt.PointingHandCursor)
        
        cancel_btn = QPushButton("❌ إلغاء")
        cancel_btn.setMinimumHeight(45)
        cancel_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        cancel_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setCursor(Qt.PointingHandCursor)
        
        buttons_layout.addWidget(save_btn)
        buttons_layout.addWidget(cancel_btn)
        
        layout.addLayout(buttons_layout)
        self.setLayout(layout)
    
    def load_patients(self):
        """تحميل قائمة المرضى"""
        patients = db.execute_query(
            "SELECT patient_id, full_name, phone FROM patients WHERE is_active = 1 ORDER BY full_name",
            fetch_all=True
        )
        
        if patients:
            for patient in patients:
                self.patient_combo.addItem(
                    f"{patient['full_name']} ({patient['phone']})",
                    patient['patient_id']
                )
    
    def save_payment(self):
        """حفظ الدفعة"""
        if self.patient_combo.currentIndex() < 0:
            QMessageBox.warning(self, "خطأ", "يرجى اختيار المريض")
            return
        
        if self.amount_input.value() <= 0:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال المبلغ")
            return
        
        user = session.get_current_user()
        
        try:
            query = """
                INSERT INTO payments 
                (patient_id, service_id, amount, payment_method, payment_date, 
                 receipt_number, notes, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """
            params = (
                self.patient_combo.currentData(),
                self.service_id,
                self.amount_input.value(),
                self.payment_method_combo.currentText(),
                self.date_input.date().toString("yyyy-MM-dd"),
                self.receipt_input.text().strip() or None,
                self.notes_input.toPlainText().strip() or None,
                user.user_id if user else None
            )
            
            db.execute_query(query, params)
            QMessageBox.information(self, "نجح", "تم تسجيل الدفعة بنجاح ✅")
            self.accept()
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")


class BillingPage(QWidget):
    """صفحة الفواتير والمدفوعات"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_payments()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان والفلاتر
        header_layout = QHBoxLayout()
        
        title = QLabel("💰 الفواتير والمدفوعات")
        title.setFont(QFont('Segoe UI', 20, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_YELLOW};")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # فلتر طريقة الدفع
        method_label = QLabel("طريقة الدفع:")
        method_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        header_layout.addWidget(method_label)
        
        self.method_filter = QComboBox()
        self.method_filter.addItems(["الكل", "نقدي", "بطاقة", "تحويل", "آجل"])
        self.method_filter.setMinimumHeight(35)
        self.method_filter.currentTextChanged.connect(self.load_payments)
        header_layout.addWidget(self.method_filter)
        
        # زر دفعة جديدة
        add_btn = QPushButton("➕ دفعة جديدة")
        add_btn.setMinimumHeight(40)
        add_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        add_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_YELLOW};")
        add_btn.clicked.connect(self.add_payment)
        add_btn.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # إحصائيات سريعة
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(15)
        
        self.total_label = QLabel("💵 الإجمالي: 0 ج.م")
        self.total_label.setFont(QFont('Segoe UI', 12, QFont.Bold))
        self.total_label.setStyleSheet(f"color: {AppTheme.ACCENT_GREEN}; padding: 10px; background-color: {AppTheme.CARD_BG}; border-radius: 8px;")
        stats_layout.addWidget(self.total_label)
        
        self.count_label = QLabel("📊 العدد: 0")
        self.count_label.setFont(QFont('Segoe UI', 12, QFont.Bold))
        self.count_label.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE}; padding: 10px; background-color: {AppTheme.CARD_BG}; border-radius: 8px;")
        stats_layout.addWidget(self.count_label)
        
        stats_layout.addStretch()
        layout.addLayout(stats_layout)
        
        # الجدول
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "الرقم", "المريض", "المبلغ", "الطريقة", "التاريخ", "رقم الإيصال", "الملاحظات", "الإجراءات"
        ])
        
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_payments(self):
        """تحميل المدفوعات"""
        method_filter = self.method_filter.currentText()
        
        query = """
            SELECT p.payment_id, p.amount, p.payment_method, p.payment_date,
                   p.receipt_number, p.notes, pat.full_name
            FROM payments p
            JOIN patients pat ON p.patient_id = pat.patient_id
        """
        
        params = []
        
        if method_filter != "الكل":
            query += " WHERE p.payment_method = ?"
            params.append(method_filter)
        
        query += " ORDER BY p.payment_date DESC, p.payment_id DESC"
        
        payments = db.execute_query(query, tuple(params) if params else None, fetch_all=True)
        
        self.table.setRowCount(0)
        total = 0
        
        if payments:
            for row_num, payment in enumerate(payments):
                self.table.insertRow(row_num)
                
                self.table.setItem(row_num, 0, QTableWidgetItem(str(payment['payment_id'])))
                self.table.setItem(row_num, 1, QTableWidgetItem(payment['full_name']))
                self.table.setItem(row_num, 2, QTableWidgetItem(f"{payment['amount']:,.2f} ج.م"))
                self.table.setItem(row_num, 3, QTableWidgetItem(payment['payment_method']))
                self.table.setItem(row_num, 4, QTableWidgetItem(str(payment['payment_date'])))
                self.table.setItem(row_num, 5, QTableWidgetItem(payment['receipt_number'] or '-'))
                self.table.setItem(row_num, 6, QTableWidgetItem(payment['notes'] or '-'))
                
                total += payment['amount']
                
                # زر حذف
                actions_widget = QWidget()
                actions_layout = QHBoxLayout()
                actions_layout.setContentsMargins(5, 2, 5, 2)
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setToolTip("حذف")
                delete_btn.setMaximumWidth(35)
                delete_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.clicked.connect(lambda checked, p=payment: self.delete_payment(p))
                
                actions_layout.addWidget(delete_btn)
                actions_layout.addStretch()
                
                actions_widget.setLayout(actions_layout)
                self.table.setCellWidget(row_num, 7, actions_widget)
        
        # تحديث الإحصائيات
        count = len(payments) if payments else 0
        self.total_label.setText(f"💵 الإجمالي: {total:,.2f} ج.م")
        self.count_label.setText(f"📊 العدد: {count}")
    
    def add_payment(self):
        """إضافة دفعة جديدة"""
        dialog = PaymentDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_payments()
    
    def delete_payment(self, payment_data):
        """حذف دفعة"""
        reply = QMessageBox.question(
            self,
            'تأكيد الحذف',
            f"هل أنت متأكد من حذف هذه الدفعة؟\nالمبلغ: {payment_data['amount']} ج.م",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                query = "DELETE FROM payments WHERE payment_id = ?"
                db.execute_query(query, (payment_data['payment_id'],))
                QMessageBox.information(self, "نجح", "تم حذف الدفعة بنجاح ✅")
                self.load_payments()
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")
