"""
صفحة إدارة الخدمات والعلاجات
Services & Treatments Management Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QTableWidget, QTableWidgetItem, QDialog,
                             QFormLayout, QLineEdit, QTextEdit, QSpinBox,
                             QDoubleSpinBox, QMessageBox, QHeaderView, QCheckBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from ui.theme import AppTheme
from utils.db_connection import db
from auth.session_manager import session


class TreatmentDialog(QDialog):
    """نافذة إضافة/تعديل علاج"""
    
    def __init__(self, parent=None, treatment_data=None):
        super().__init__(parent)
        self.treatment_data = treatment_data
        self.is_edit_mode = treatment_data is not None
        self.setup_ui()
        
        if self.is_edit_mode:
            self.load_treatment_data()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        title = "تعديل علاج" if self.is_edit_mode else "إضافة علاج جديد"
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumSize(550, 500)
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title_label = QLabel(f"{'✏️' if self.is_edit_mode else '➕'} {title}")
        title_label.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title_label.setStyleSheet(f"color: {AppTheme.ACCENT_TEAL};")
        layout.addWidget(title_label)
        
        # النموذج
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        # اسم العلاج
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("مثال: حشو عادي")
        self.name_input.setMinimumHeight(40)
        form_layout.addRow("اسم العلاج *:", self.name_input)
        
        # الوصف
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("وصف مختصر للعلاج...")
        self.description_input.setMaximumHeight(80)
        form_layout.addRow("الوصف:", self.description_input)
        
        # السعر الأساسي
        self.price_input = QDoubleSpinBox()
        self.price_input.setRange(0, 999999)
        self.price_input.setSuffix(" ج.م")
        self.price_input.setMinimumHeight(40)
        form_layout.addRow("السعر الأساسي *:", self.price_input)
        
        # المدة بالدقائق
        self.duration_input = QSpinBox()
        self.duration_input.setRange(5, 300)
        self.duration_input.setValue(30)
        self.duration_input.setSuffix(" دقيقة")
        self.duration_input.setMinimumHeight(40)
        form_layout.addRow("المدة المتوقعة:", self.duration_input)
        
        # نشط
        self.active_checkbox = QCheckBox("العلاج متاح ونشط")
        self.active_checkbox.setChecked(True)
        form_layout.addRow("الحالة:", self.active_checkbox)
        
        layout.addLayout(form_layout)
        
        # الأزرار
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        save_btn = QPushButton("💾 حفظ")
        save_btn.setMinimumHeight(45)
        save_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        save_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_GREEN};")
        save_btn.clicked.connect(self.save_treatment)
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
    
    def load_treatment_data(self):
        """تحميل بيانات العلاج للتعديل"""
        if self.treatment_data:
            self.name_input.setText(str(self.treatment_data.get('treatment_name', '')))
            self.description_input.setPlainText(str(self.treatment_data.get('description', '')))
            self.price_input.setValue(float(self.treatment_data.get('base_price', 0)))
            self.duration_input.setValue(int(self.treatment_data.get('duration_minutes', 30)))
            self.active_checkbox.setChecked(bool(self.treatment_data.get('is_active', 1)))
    
    def save_treatment(self):
        """حفظ العلاج"""
        name = self.name_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال اسم العلاج")
            return
        
        data = {
            'treatment_name': name,
            'description': self.description_input.toPlainText().strip(),
            'base_price': self.price_input.value(),
            'duration_minutes': self.duration_input.value(),
            'is_active': 1 if self.active_checkbox.isChecked() else 0
        }
        
        try:
            if self.is_edit_mode:
                query = """
                    UPDATE treatments 
                    SET treatment_name = ?, description = ?, base_price = ?,
                        duration_minutes = ?, is_active = ?
                    WHERE treatment_id = ?
                """
                params = (
                    data['treatment_name'], data['description'], data['base_price'],
                    data['duration_minutes'], data['is_active'],
                    self.treatment_data['treatment_id']
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم تحديث العلاج بنجاح ✅")
            else:
                query = """
                    INSERT INTO treatments 
                    (treatment_name, description, base_price, duration_minutes, is_active)
                    VALUES (?, ?, ?, ?, ?)
                """
                params = (
                    data['treatment_name'], data['description'], data['base_price'],
                    data['duration_minutes'], data['is_active']
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم إضافة العلاج بنجاح ✅")
            
            self.accept()
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")


class ServicesPage(QWidget):
    """صفحة إدارة الخدمات والعلاجات"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_treatments()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        header_layout = QHBoxLayout()
        
        title = QLabel("💊 إدارة الخدمات والعلاجات")
        title.setFont(QFont('Segoe UI', 20, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_TEAL};")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # زر إضافة علاج جديد
        add_btn = QPushButton("➕ علاج جديد")
        add_btn.setMinimumHeight(40)
        add_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        add_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_TEAL};")
        add_btn.clicked.connect(self.add_treatment)
        add_btn.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # الجدول
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "الرقم", "اسم العلاج", "الوصف", "السعر", "المدة", "الإجراءات"
        ])
        
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        
        layout.addWidget(self.table)
        
        # شريط المعلومات
        self.info_label = QLabel()
        self.info_label.setFont(QFont('Segoe UI', 10))
        self.info_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        layout.addWidget(self.info_label)
        
        self.setLayout(layout)
    
    def load_treatments(self):
        """تحميل العلاجات"""
        query = """
            SELECT treatment_id, treatment_name, description, base_price,
                   duration_minutes, is_active
            FROM treatments
            ORDER BY treatment_name
        """
        
        treatments = db.execute_query(query, fetch_all=True)
        
        self.table.setRowCount(0)
        
        if treatments:
            for row_num, treatment in enumerate(treatments):
                self.table.insertRow(row_num)
                
                # البيانات
                self.table.setItem(row_num, 0, QTableWidgetItem(str(treatment['treatment_id'])))
                self.table.setItem(row_num, 1, QTableWidgetItem(treatment['treatment_name']))
                self.table.setItem(row_num, 2, QTableWidgetItem(treatment['description'] or '-'))
                self.table.setItem(row_num, 3, QTableWidgetItem(f"{treatment['base_price']:.2f} ج.م"))
                self.table.setItem(row_num, 4, QTableWidgetItem(f"{treatment['duration_minutes']} د"))
                
                # أزرار الإجراءات
                actions_widget = QWidget()
                actions_layout = QHBoxLayout()
                actions_layout.setContentsMargins(5, 2, 5, 2)
                actions_layout.setSpacing(5)
                
                edit_btn = QPushButton("✏️")
                edit_btn.setToolTip("تعديل")
                edit_btn.setMaximumWidth(35)
                edit_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_BLUE}; color: white;")
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.clicked.connect(lambda checked, t=treatment: self.edit_treatment(t))
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setToolTip("حذف")
                delete_btn.setMaximumWidth(35)
                delete_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.clicked.connect(lambda checked, t=treatment: self.delete_treatment(t))
                
                # حالة العلاج
                status_btn = QPushButton("✓" if treatment['is_active'] else "✗")
                status_btn.setToolTip("نشط" if treatment['is_active'] else "معطل")
                status_btn.setMaximumWidth(35)
                color = AppTheme.ACCENT_GREEN if treatment['is_active'] else AppTheme.TEXT_DISABLED
                status_btn.setStyleSheet(f"background-color: {color}; color: white;")
                
                actions_layout.addWidget(status_btn)
                actions_layout.addWidget(edit_btn)
                actions_layout.addWidget(delete_btn)
                actions_layout.addStretch()
                
                actions_widget.setLayout(actions_layout)
                self.table.setCellWidget(row_num, 5, actions_widget)
        
        count = len(treatments) if treatments else 0
        active_count = sum(1 for t in treatments if t['is_active']) if treatments else 0
        self.info_label.setText(f"📊 إجمالي العلاجات: {count} | النشطة: {active_count}")
    
    def add_treatment(self):
        """إضافة علاج جديد"""
        dialog = TreatmentDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_treatments()
    
    def edit_treatment(self, treatment_data):
        """تعديل علاج"""
        dialog = TreatmentDialog(self, treatment_data)
        if dialog.exec_() == QDialog.Accepted:
            self.load_treatments()
    
    def delete_treatment(self, treatment_data):
        """حذف علاج"""
        reply = QMessageBox.question(
            self,
            'تأكيد الحذف',
            f"هل أنت متأكد من حذف العلاج:\n{treatment_data['treatment_name']}؟",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                query = "UPDATE treatments SET is_active = 0 WHERE treatment_id = ?"
                db.execute_query(query, (treatment_data['treatment_id'],))
                QMessageBox.information(self, "نجح", "تم حذف العلاج بنجاح ✅")
                self.load_treatments()
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")
