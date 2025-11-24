"""
صفحة إدارة المرضى
Patients Management Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QLineEdit, QTableWidget, QTableWidgetItem,
                             QDialog, QFormLayout, QComboBox, QTextEdit,
                             QDateEdit, QMessageBox, QHeaderView, QFrame)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from ui.theme import AppTheme
from utils.db_connection import db
from auth.session_manager import session


class PatientDialog(QDialog):
    """نافذة إضافة/تعديل مريض"""
    
    def __init__(self, parent=None, patient_data=None):
        super().__init__(parent)
        self.patient_data = patient_data
        self.is_edit_mode = patient_data is not None
        self.setup_ui()
        
        if self.is_edit_mode:
            self.load_patient_data()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        title = "تعديل بيانات المريض" if self.is_edit_mode else "إضافة مريض جديد"
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumSize(600, 700)
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title_label = QLabel(f"{'✏️' if self.is_edit_mode else '➕'} {title}")
        title_label.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title_label.setStyleSheet(f"color: {AppTheme.ACCENT_BLUE};")
        layout.addWidget(title_label)
        
        # النموذج
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        # الاسم الكامل
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("أدخل الاسم الكامل")
        self.name_input.setMinimumHeight(40)
        form_layout.addRow("الاسم الكامل *:", self.name_input)
        
        # رقم الهاتف
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("مثال: 01012345678")
        self.phone_input.setMinimumHeight(40)
        form_layout.addRow("رقم الهاتف *:", self.phone_input)
        
        # النوع
        self.gender_combo = QComboBox()
        self.gender_combo.addItems(["ذكر", "أنثى"])
        self.gender_combo.setMinimumHeight(40)
        form_layout.addRow("النوع *:", self.gender_combo)
        
        # تاريخ الميلاد
        self.birthdate_input = QDateEdit()
        self.birthdate_input.setCalendarPopup(True)
        self.birthdate_input.setDate(QDate.currentDate().addYears(-30))
        self.birthdate_input.setDisplayFormat("yyyy-MM-dd")
        self.birthdate_input.setMinimumHeight(40)
        form_layout.addRow("تاريخ الميلاد:", self.birthdate_input)
        
        # فصيلة الدم
        self.blood_type_combo = QComboBox()
        self.blood_type_combo.addItems([
            "غير معروف", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"
        ])
        self.blood_type_combo.setMinimumHeight(40)
        form_layout.addRow("فصيلة الدم:", self.blood_type_combo)
        
        # العنوان
        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("المدينة، الشارع")
        self.address_input.setMinimumHeight(40)
        form_layout.addRow("العنوان:", self.address_input)
        
        # الحساسية
        self.allergies_input = QTextEdit()
        self.allergies_input.setPlaceholderText("أدخل أي حساسية للأدوية أو الأطعمة")
        self.allergies_input.setMaximumHeight(80)
        form_layout.addRow("الحساسية:", self.allergies_input)
        
        # ملاحظات طبية
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("ملاحظات طبية إضافية")
        self.notes_input.setMaximumHeight(100)
        form_layout.addRow("ملاحظات طبية:", self.notes_input)
        
        layout.addLayout(form_layout)
        
        # الأزرار
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        save_btn = QPushButton("💾 حفظ")
        save_btn.setMinimumHeight(45)
        save_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        save_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {AppTheme.ACCENT_GREEN};
                color: {AppTheme.PRIMARY_BG};
            }}
        """)
        save_btn.clicked.connect(self.save_patient)
        save_btn.setCursor(Qt.PointingHandCursor)
        
        cancel_btn = QPushButton("❌ إلغاء")
        cancel_btn.setMinimumHeight(45)
        cancel_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {AppTheme.ACCENT_RED};
                color: white;
            }}
        """)
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setCursor(Qt.PointingHandCursor)
        
        buttons_layout.addWidget(save_btn)
        buttons_layout.addWidget(cancel_btn)
        
        layout.addLayout(buttons_layout)
        self.setLayout(layout)
    
    def load_patient_data(self):
        """تحميل بيانات المريض للتعديل"""
        if self.patient_data:
            self.name_input.setText(str(self.patient_data.get('full_name', '')))
            self.phone_input.setText(str(self.patient_data.get('phone', '')))
            self.gender_combo.setCurrentText(str(self.patient_data.get('gender', 'ذكر')))
            self.address_input.setText(str(self.patient_data.get('address', '')))
            self.blood_type_combo.setCurrentText(str(self.patient_data.get('blood_type', 'غير معروف')))
            self.allergies_input.setPlainText(str(self.patient_data.get('allergies', '')))
            self.notes_input.setPlainText(str(self.patient_data.get('medical_notes', '')))
            
            # تاريخ الميلاد
            if self.patient_data.get('date_of_birth'):
                dob = QDate.fromString(str(self.patient_data['date_of_birth']), "yyyy-MM-dd")
                if dob.isValid():
                    self.birthdate_input.setDate(dob)
    
    def save_patient(self):
        """حفظ بيانات المريض"""
        # التحقق من البيانات المطلوبة
        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال اسم المريض")
            return
        
        if not phone:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال رقم الهاتف")
            return
        
        # جمع البيانات
        user = session.get_current_user()
        data = {
            'full_name': name,
            'phone': phone,
            'gender': self.gender_combo.currentText(),
            'date_of_birth': self.birthdate_input.date().toString("yyyy-MM-dd"),
            'blood_type': self.blood_type_combo.currentText(),
            'address': self.address_input.text().strip(),
            'allergies': self.allergies_input.toPlainText().strip(),
            'medical_notes': self.notes_input.toPlainText().strip(),
        }
        
        try:
            if self.is_edit_mode:
                # تحديث المريض
                query = """
                    UPDATE patients 
                    SET full_name = ?, phone = ?, gender = ?, date_of_birth = ?,
                        blood_type = ?, address = ?, allergies = ?, medical_notes = ?
                    WHERE patient_id = ?
                """
                params = (
                    data['full_name'], data['phone'], data['gender'], data['date_of_birth'],
                    data['blood_type'], data['address'], data['allergies'], data['medical_notes'],
                    self.patient_data['patient_id']
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم تحديث بيانات المريض بنجاح ✅")
            else:
                # إضافة مريض جديد
                query = """
                    INSERT INTO patients 
                    (full_name, phone, gender, date_of_birth, blood_type, address, 
                     allergies, medical_notes, created_by)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """
                params = (
                    data['full_name'], data['phone'], data['gender'], data['date_of_birth'],
                    data['blood_type'], data['address'], data['allergies'], data['medical_notes'],
                    user.user_id if user else None
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم إضافة المريض بنجاح ✅")
            
            self.accept()
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"حدث خطأ أثناء حفظ البيانات:\n{str(e)}")


class PatientsPage(QWidget):
    """صفحة إدارة المرضى"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_patients()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان والبحث
        header_layout = QHBoxLayout()
        
        title = QLabel("👥 إدارة المرضى")
        title.setFont(QFont('Segoe UI', 20, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_GREEN};")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # شريط البحث
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 بحث بالاسم أو رقم الهاتف...")
        self.search_input.setMinimumWidth(300)
        self.search_input.setMinimumHeight(40)
        self.search_input.textChanged.connect(self.search_patients)
        header_layout.addWidget(self.search_input)
        
        # زر إضافة مريض جديد
        add_btn = QPushButton("➕ مريض جديد")
        add_btn.setMinimumHeight(40)
        add_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        add_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {AppTheme.ACCENT_GREEN};
                color: {AppTheme.PRIMARY_BG};
                padding: 10px 20px;
            }}
        """)
        add_btn.clicked.connect(self.add_patient)
        add_btn.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # الجدول
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "الرقم", "الاسم", "الهاتف", "النوع", "تاريخ الميلاد",
            "فصيلة الدم", "العنوان", "تاريخ التسجيل", "الإجراءات"
        ])
        
        # تنسيق الجدول
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {AppTheme.CARD_BG};
                alternate-background-color: {AppTheme.SECONDARY_BG};
                gridline-color: {AppTheme.BORDER_COLOR};
            }}
        """)
        
        # تعديل عرض الأعمدة
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)  # عمود الاسم
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        
        layout.addWidget(self.table)
        
        # شريط المعلومات
        info_bar = QLabel()
        info_bar.setFont(QFont('Segoe UI', 10))
        info_bar.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY}; padding: 10px;")
        self.info_label = info_bar
        layout.addWidget(info_bar)
        
        self.setLayout(layout)
    
    def load_patients(self):
        """تحميل قائمة المرضى"""
        query = """
            SELECT patient_id, full_name, phone, gender, date_of_birth,
                   blood_type, address, created_at
            FROM patients
            WHERE is_active = 1
            ORDER BY created_at DESC
        """
        
        patients = db.execute_query(query, fetch_all=True)
        
        self.table.setRowCount(0)
        
        if patients:
            for row_num, patient in enumerate(patients):
                self.table.insertRow(row_num)
                
                # البيانات
                self.table.setItem(row_num, 0, QTableWidgetItem(str(patient['patient_id'])))
                self.table.setItem(row_num, 1, QTableWidgetItem(patient['full_name']))
                self.table.setItem(row_num, 2, QTableWidgetItem(patient['phone']))
                self.table.setItem(row_num, 3, QTableWidgetItem(patient['gender']))
                self.table.setItem(row_num, 4, QTableWidgetItem(str(patient['date_of_birth']) if patient['date_of_birth'] else '-'))
                self.table.setItem(row_num, 5, QTableWidgetItem(patient['blood_type']))
                self.table.setItem(row_num, 6, QTableWidgetItem(patient['address'] if patient['address'] else '-'))
                self.table.setItem(row_num, 7, QTableWidgetItem(str(patient['created_at'])[:10]))
                
                # أزرار الإجراءات
                actions_widget = QWidget()
                actions_layout = QHBoxLayout()
                actions_layout.setContentsMargins(5, 2, 5, 2)
                actions_layout.setSpacing(5)
                
                edit_btn = QPushButton("✏️")
                edit_btn.setToolTip("تعديل")
                edit_btn.setMaximumWidth(35)
                edit_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_BLUE}; color: white; font-size: 14px;")
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.clicked.connect(lambda checked, p=patient: self.edit_patient(p))
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setToolTip("حذف")
                delete_btn.setMaximumWidth(35)
                delete_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white; font-size: 14px;")
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.clicked.connect(lambda checked, p=patient: self.delete_patient(p))
                
                actions_layout.addWidget(edit_btn)
                actions_layout.addWidget(delete_btn)
                actions_layout.addStretch()
                
                actions_widget.setLayout(actions_layout)
                self.table.setCellWidget(row_num, 8, actions_widget)
        
        # تحديث المعلومات
        count = len(patients) if patients else 0
        self.info_label.setText(f"📊 إجمالي المرضى: {count}")
    
    def search_patients(self):
        """البحث عن المرضى"""
        search_text = self.search_input.text().strip()
        
        if not search_text:
            self.load_patients()
            return
        
        query = """
            SELECT patient_id, full_name, phone, gender, date_of_birth,
                   blood_type, address, created_at
            FROM patients
            WHERE is_active = 1 
              AND (full_name LIKE ? OR phone LIKE ?)
            ORDER BY created_at DESC
        """
        
        search_pattern = f"%{search_text}%"
        patients = db.execute_query(query, (search_pattern, search_pattern), fetch_all=True)
        
        self.table.setRowCount(0)
        
        if patients:
            for row_num, patient in enumerate(patients):
                self.table.insertRow(row_num)
                
                self.table.setItem(row_num, 0, QTableWidgetItem(str(patient['patient_id'])))
                self.table.setItem(row_num, 1, QTableWidgetItem(patient['full_name']))
                self.table.setItem(row_num, 2, QTableWidgetItem(patient['phone']))
                self.table.setItem(row_num, 3, QTableWidgetItem(patient['gender']))
                self.table.setItem(row_num, 4, QTableWidgetItem(str(patient['date_of_birth']) if patient['date_of_birth'] else '-'))
                self.table.setItem(row_num, 5, QTableWidgetItem(patient['blood_type']))
                self.table.setItem(row_num, 6, QTableWidgetItem(patient['address'] if patient['address'] else '-'))
                self.table.setItem(row_num, 7, QTableWidgetItem(str(patient['created_at'])[:10]))
                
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
                edit_btn.clicked.connect(lambda checked, p=patient: self.edit_patient(p))
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setToolTip("حذف")
                delete_btn.setMaximumWidth(35)
                delete_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.clicked.connect(lambda checked, p=patient: self.delete_patient(p))
                
                actions_layout.addWidget(edit_btn)
                actions_layout.addWidget(delete_btn)
                actions_layout.addStretch()
                
                actions_widget.setLayout(actions_layout)
                self.table.setCellWidget(row_num, 8, actions_widget)
        
        count = len(patients) if patients else 0
        self.info_label.setText(f"🔍 نتائج البحث: {count}")
    
    def add_patient(self):
        """إضافة مريض جديد"""
        dialog = PatientDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_patients()
    
    def edit_patient(self, patient_data):
        """تعديل بيانات مريض"""
        dialog = PatientDialog(self, patient_data)
        if dialog.exec_() == QDialog.Accepted:
            self.load_patients()
    
    def delete_patient(self, patient_data):
        """حذف مريض (حذف منطقي)"""
        reply = QMessageBox.question(
            self,
            'تأكيد الحذف',
            f"هل أنت متأكد من حذف المريض:\n{patient_data['full_name']}؟",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                query = "UPDATE patients SET is_active = 0 WHERE patient_id = ?"
                db.execute_query(query, (patient_data['patient_id'],))
                QMessageBox.information(self, "نجح", "تم حذف المريض بنجاح ✅")
                self.load_patients()
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"حدث خطأ أثناء الحذف:\n{str(e)}")
