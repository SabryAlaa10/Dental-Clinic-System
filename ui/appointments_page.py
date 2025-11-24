"""
صفحة إدارة المواعيد
Appointments Management Page
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QTableWidget, QTableWidgetItem, QDialog,
                             QFormLayout, QComboBox, QTextEdit, QDateEdit,
                             QTimeEdit, QMessageBox, QHeaderView, QCalendarWidget,
                             QFrame, QGridLayout)
from PyQt5.QtCore import Qt, QDate, QTime
from PyQt5.QtGui import QFont, QTextCharFormat, QColor
from ui.theme import AppTheme
from utils.db_connection import db
from auth.session_manager import session


class AppointmentDialog(QDialog):
    """نافذة إضافة/تعديل موعد"""
    
    def __init__(self, parent=None, appointment_data=None, selected_date=None):
        super().__init__(parent)
        self.appointment_data = appointment_data
        self.selected_date = selected_date
        self.is_edit_mode = appointment_data is not None
        self.setup_ui()
        
        if self.is_edit_mode:
            self.load_appointment_data()
        elif selected_date:
            self.date_input.setDate(selected_date)
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        title = "تعديل موعد" if self.is_edit_mode else "حجز موعد جديد"
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumSize(550, 600)
        self.setStyleSheet(AppTheme.get_stylesheet())
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # العنوان
        title_label = QLabel(f"{'✏️' if self.is_edit_mode else '📅'} {title}")
        title_label.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title_label.setStyleSheet(f"color: {AppTheme.ACCENT_PURPLE};")
        layout.addWidget(title_label)
        
        # النموذج
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        # اختيار المريض
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumHeight(40)
        self.load_patients()
        form_layout.addRow("المريض *:", self.patient_combo)
        
        # اختيار الطبيب
        self.doctor_combo = QComboBox()
        self.doctor_combo.setMinimumHeight(40)
        self.load_doctors()
        form_layout.addRow("الطبيب:", self.doctor_combo)
        
        # التاريخ
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        self.date_input.setMinimumHeight(40)
        form_layout.addRow("التاريخ *:", self.date_input)
        
        # وقت البداية
        self.start_time_input = QTimeEdit()
        self.start_time_input.setTime(QTime(9, 0))
        self.start_time_input.setDisplayFormat("hh:mm AP")
        self.start_time_input.setMinimumHeight(40)
        form_layout.addRow("وقت البداية *:", self.start_time_input)
        
        # وقت النهاية
        self.end_time_input = QTimeEdit()
        self.end_time_input.setTime(QTime(10, 0))
        self.end_time_input.setDisplayFormat("hh:mm AP")
        self.end_time_input.setMinimumHeight(40)
        form_layout.addRow("وقت النهاية *:", self.end_time_input)
        
        # الحالة
        self.status_combo = QComboBox()
        self.status_combo.addItems(["محجوز", "مكتمل", "ملغي", "متأخر"])
        self.status_combo.setMinimumHeight(40)
        form_layout.addRow("الحالة:", self.status_combo)
        
        # ملاحظات
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("ملاحظات إضافية...")
        self.notes_input.setMaximumHeight(100)
        form_layout.addRow("ملاحظات:", self.notes_input)
        
        layout.addLayout(form_layout)
        
        # الأزرار
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        save_btn = QPushButton("💾 حفظ")
        save_btn.setMinimumHeight(45)
        save_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        save_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_GREEN};")
        save_btn.clicked.connect(self.save_appointment)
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
    
    def load_doctors(self):
        """تحميل قائمة الأطباء"""
        self.doctor_combo.addItem("-- بدون طبيب --", None)
        
        doctors = db.execute_query(
            "SELECT user_id, full_name FROM users WHERE role = 'doctor' AND is_active = 1 ORDER BY full_name",
            fetch_all=True
        )
        
        if doctors:
            for doctor in doctors:
                self.doctor_combo.addItem(doctor['full_name'], doctor['user_id'])
    
    def load_appointment_data(self):
        """تحميل بيانات الموعد للتعديل"""
        if self.appointment_data:
            # تحديد المريض
            for i in range(self.patient_combo.count()):
                if self.patient_combo.itemData(i) == self.appointment_data['patient_id']:
                    self.patient_combo.setCurrentIndex(i)
                    break
            
            # تحديد الطبيب
            if self.appointment_data.get('doctor_id'):
                for i in range(self.doctor_combo.count()):
                    if self.doctor_combo.itemData(i) == self.appointment_data['doctor_id']:
                        self.doctor_combo.setCurrentIndex(i)
                        break
            
            # التاريخ
            date = QDate.fromString(str(self.appointment_data['appointment_date']), "yyyy-MM-dd")
            if date.isValid():
                self.date_input.setDate(date)
            
            # الأوقات
            start_time = QTime.fromString(str(self.appointment_data['start_time']), "HH:mm:ss")
            if start_time.isValid():
                self.start_time_input.setTime(start_time)
            
            end_time = QTime.fromString(str(self.appointment_data['end_time']), "HH:mm:ss")
            if end_time.isValid():
                self.end_time_input.setTime(end_time)
            
            # الحالة
            self.status_combo.setCurrentText(str(self.appointment_data['status']))
            
            # الملاحظات
            if self.appointment_data.get('notes'):
                self.notes_input.setPlainText(str(self.appointment_data['notes']))
    
    def save_appointment(self):
        """حفظ الموعد"""
        if self.patient_combo.currentIndex() < 0:
            QMessageBox.warning(self, "خطأ", "يرجى اختيار المريض")
            return
        
        user = session.get_current_user()
        patient_id = self.patient_combo.currentData()
        doctor_id = self.doctor_combo.currentData()
        
        data = {
            'patient_id': patient_id,
            'doctor_id': doctor_id,
            'appointment_date': self.date_input.date().toString("yyyy-MM-dd"),
            'start_time': self.start_time_input.time().toString("HH:mm:ss"),
            'end_time': self.end_time_input.time().toString("HH:mm:ss"),
            'status': self.status_combo.currentText(),
            'notes': self.notes_input.toPlainText().strip(),
        }
        
        try:
            if self.is_edit_mode:
                query = """
                    UPDATE appointments 
                    SET patient_id = ?, doctor_id = ?, appointment_date = ?,
                        start_time = ?, end_time = ?, status = ?, notes = ?
                    WHERE appointment_id = ?
                """
                params = (
                    data['patient_id'], data['doctor_id'], data['appointment_date'],
                    data['start_time'], data['end_time'], data['status'], data['notes'],
                    self.appointment_data['appointment_id']
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم تحديث الموعد بنجاح ✅")
            else:
                query = """
                    INSERT INTO appointments 
                    (patient_id, doctor_id, appointment_date, start_time, end_time, status, notes, created_by)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """
                params = (
                    data['patient_id'], data['doctor_id'], data['appointment_date'],
                    data['start_time'], data['end_time'], data['status'], data['notes'],
                    user.user_id if user else None
                )
                db.execute_query(query, params)
                QMessageBox.information(self, "نجح", "تم حجز الموعد بنجاح ✅")
            
            self.accept()
        
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")


class AppointmentsPage(QWidget):
    """صفحة إدارة المواعيد"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_appointments()
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        layout = QHBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # القسم الأيسر - التقويم
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_layout.setSpacing(15)
        
        # العنوان
        title = QLabel("📅 تقويم المواعيد")
        title.setFont(QFont('Segoe UI', 16, QFont.Bold))
        title.setStyleSheet(f"color: {AppTheme.ACCENT_PURPLE};")
        left_layout.addWidget(title)
        
        # التقويم
        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)
        self.calendar.setMinimumHeight(350)
        self.calendar.clicked.connect(self.calendar_date_changed)
        
        # تنسيق التقويم
        self.calendar.setStyleSheet(f"""
            QCalendarWidget QWidget {{
                background-color: {AppTheme.CARD_BG};
            }}
            QCalendarWidget QTableView {{
                selection-background-color: {AppTheme.ACCENT_PURPLE};
                background-color: {AppTheme.CARD_BG};
            }}
        """)
        
        left_layout.addWidget(self.calendar)
        
        # زر حجز موعد جديد
        add_btn = QPushButton("➕ حجز موعد جديد")
        add_btn.setMinimumHeight(45)
        add_btn.setFont(QFont('Segoe UI', 11, QFont.Bold))
        add_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_PURPLE};")
        add_btn.clicked.connect(self.add_appointment)
        add_btn.setCursor(Qt.PointingHandCursor)
        left_layout.addWidget(add_btn)
        
        left_layout.addStretch()
        left_panel.setLayout(left_layout)
        left_panel.setMaximumWidth(400)
        
        # القسم الأيمن - قائمة المواعيد
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        right_layout.setSpacing(15)
        
        # العنوان وتصفية الحالة
        header_layout = QHBoxLayout()
        
        appointments_title = QLabel("📋 قائمة المواعيد")
        appointments_title.setFont(QFont('Segoe UI', 16, QFont.Bold))
        appointments_title.setStyleSheet(f"color: {AppTheme.ACCENT_PURPLE};")
        header_layout.addWidget(appointments_title)
        
        header_layout.addStretch()
        
        # فلتر الحالة
        status_label = QLabel("الحالة:")
        status_label.setStyleSheet(f"color: {AppTheme.TEXT_PRIMARY};")
        header_layout.addWidget(status_label)
        
        self.status_filter = QComboBox()
        self.status_filter.addItems(["الكل", "محجوز", "مكتمل", "ملغي", "متأخر"])
        self.status_filter.setMinimumHeight(35)
        self.status_filter.currentTextChanged.connect(self.load_appointments)
        header_layout.addWidget(self.status_filter)
        
        right_layout.addLayout(header_layout)
        
        # الجدول
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "المريض", "الطبيب", "التاريخ", "من", "إلى", "الحالة", "الإجراءات"
        ])
        
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        
        right_layout.addWidget(self.table)
        
        # شريط المعلومات
        self.info_label = QLabel()
        self.info_label.setFont(QFont('Segoe UI', 10))
        self.info_label.setStyleSheet(f"color: {AppTheme.TEXT_SECONDARY};")
        right_layout.addWidget(self.info_label)
        
        right_panel.setLayout(right_layout)
        
        # إضافة الأقسام للتخطيط الرئيسي
        layout.addWidget(left_panel)
        layout.addWidget(right_panel, 1)
        
        self.setLayout(layout)
        
        # تحديث ألوان التقويم
        self.update_calendar_dates()
    
    def calendar_date_changed(self, date):
        """عند تغيير تاريخ التقويم"""
        self.load_appointments()
    
    def update_calendar_dates(self):
        """تحديث ألوان التواريخ في التقويم"""
        # الحصول على المواعيد
        appointments = db.execute_query(
            "SELECT DISTINCT appointment_date FROM appointments WHERE status != 'ملغي'",
            fetch_all=True
        )
        
        if appointments:
            # تنسيق التواريخ التي لها مواعيد
            format_with_appointments = QTextCharFormat()
            format_with_appointments.setBackground(QColor(AppTheme.ACCENT_PURPLE))
            format_with_appointments.setForeground(QColor(AppTheme.PRIMARY_BG))
            
            for app in appointments:
                date = QDate.fromString(str(app['appointment_date']), "yyyy-MM-dd")
                if date.isValid():
                    self.calendar.setDateTextFormat(date, format_with_appointments)
    
    def load_appointments(self):
        """تحميل المواعيد"""
        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        status_filter = self.status_filter.currentText()
        
        query = """
            SELECT a.appointment_id, a.appointment_date, a.start_time, a.end_time, a.status,
                   p.full_name as patient_name, u.full_name as doctor_name
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            LEFT JOIN users u ON a.doctor_id = u.user_id
            WHERE a.appointment_date = ?
        """
        
        params = [selected_date]
        
        if status_filter != "الكل":
            query += " AND a.status = ?"
            params.append(status_filter)
        
        query += " ORDER BY a.start_time"
        
        appointments = db.execute_query(query, tuple(params), fetch_all=True)
        
        self.table.setRowCount(0)
        
        if appointments:
            for row_num, app in enumerate(appointments):
                self.table.insertRow(row_num)
                
                self.table.setItem(row_num, 0, QTableWidgetItem(app['patient_name']))
                self.table.setItem(row_num, 1, QTableWidgetItem(app['doctor_name'] or '-'))
                self.table.setItem(row_num, 2, QTableWidgetItem(str(app['appointment_date'])))
                self.table.setItem(row_num, 3, QTableWidgetItem(str(app['start_time'])[:5]))
                self.table.setItem(row_num, 4, QTableWidgetItem(str(app['end_time'])[:5]))
                
                # تلوين حالة الموعد
                status_item = QTableWidgetItem(app['status'])
                if app['status'] == 'محجوز':
                    status_item.setForeground(QColor(AppTheme.ACCENT_BLUE))
                elif app['status'] == 'مكتمل':
                    status_item.setForeground(QColor(AppTheme.ACCENT_GREEN))
                elif app['status'] == 'ملغي':
                    status_item.setForeground(QColor(AppTheme.ACCENT_RED))
                elif app['status'] == 'متأخر':
                    status_item.setForeground(QColor(AppTheme.ACCENT_YELLOW))
                
                self.table.setItem(row_num, 5, status_item)
                
                # أزرار الإجراءات
                actions_widget = QWidget()
                actions_layout = QHBoxLayout()
                actions_layout.setContentsMargins(5, 2, 5, 2)
                actions_layout.setSpacing(5)
                
                # الحصول على البيانات الكاملة للموعد
                full_app_query = "SELECT * FROM appointments WHERE appointment_id = ?"
                full_app = db.execute_query(full_app_query, (app['appointment_id'],), fetch_one=True)
                
                edit_btn = QPushButton("✏️")
                edit_btn.setToolTip("تعديل")
                edit_btn.setMaximumWidth(35)
                edit_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_BLUE}; color: white;")
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.clicked.connect(lambda checked, a=full_app: self.edit_appointment(a))
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setToolTip("حذف")
                delete_btn.setMaximumWidth(35)
                delete_btn.setStyleSheet(f"background-color: {AppTheme.ACCENT_RED}; color: white;")
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.clicked.connect(lambda checked, a=full_app: self.delete_appointment(a))
                
                actions_layout.addWidget(edit_btn)
                actions_layout.addWidget(delete_btn)
                actions_layout.addStretch()
                
                actions_widget.setLayout(actions_layout)
                self.table.setCellWidget(row_num, 6, actions_widget)
        
        count = len(appointments) if appointments else 0
        self.info_label.setText(f"📊 عدد المواعيد: {count} في {selected_date}")
    
    def add_appointment(self):
        """إضافة موعد جديد"""
        dialog = AppointmentDialog(self, selected_date=self.calendar.selectedDate())
        if dialog.exec_() == QDialog.Accepted:
            self.load_appointments()
            self.update_calendar_dates()
    
    def edit_appointment(self, appointment_data):
        """تعديل موعد"""
        dialog = AppointmentDialog(self, appointment_data)
        if dialog.exec_() == QDialog.Accepted:
            self.load_appointments()
            self.update_calendar_dates()
    
    def delete_appointment(self, appointment_data):
        """حذف موعد"""
        reply = QMessageBox.question(
            self,
            'تأكيد الحذف',
            f"هل أنت متأكد من حذف هذا الموعد؟",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                query = "DELETE FROM appointments WHERE appointment_id = ?"
                db.execute_query(query, (appointment_data['appointment_id'],))
                QMessageBox.information(self, "نجح", "تم حذف الموعد بنجاح ✅")
                self.load_appointments()
                self.update_calendar_dates()
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"حدث خطأ:\n{str(e)}")
