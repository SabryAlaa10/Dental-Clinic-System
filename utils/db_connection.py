# الاتصال بقاعدة البيانات
"""
وحدة الاتصال بقاعدة البيانات (SQLite/MySQL)
Database Connection Manager
"""

import sqlite3
import os
from config.database_config import databaseConfig

class DBConnection:

    _instance = None
    _connection = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DBConnection, cls).__new__(cls)
        return cls._instance
    
    def connect(self):
        try:
            if databaseConfig.DB_TYPE == 'sqlite':
                # إنشاء مجلد database إذا لم يكن موجوداً
                db_dir = os.path.dirname(databaseConfig.DB_PATH)
                if not os.path.exists(db_dir):
                    os.makedirs(db_dir)
                
                self._connection = sqlite3.connect(databaseConfig.DB_PATH, check_same_thread=False)
                self._connection.row_factory = sqlite3.Row  # للحصول على النتائج كـ dictionary
                print("✅ تم الاتصال بقاعدة البيانات SQLite بنجاح")
                self._initialize_database()
                return True
            else:
                # استخدام MySQL (الكود القديم)
                import mysql.connector
                from mysql.connector import Error
                if self._connection is None or not self._connection.is_connected():
                    self._connection = mysql.connector.connect(
                        **databaseConfig.get_db_connection()
                    )
                    print("✅ تم الاتصال بقاعدة البيانات MySQL بنجاح")
                    return True
                return True
        except Exception as e:
            print(f"❌ خطأ في الاتصال بقاعدة البيانات: {e}")
            return False
    
    def _initialize_database(self):
        """إنشاء الجداول إذا لم تكن موجودة"""
        cursor = self._connection.cursor()
        
        # جدول المستخدمين
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users(
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'receptionist' CHECK(role IN ('admin', 'doctor', 'receptionist')),
                phone TEXT,
                email TEXT,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # إضافة المستخدم الافتراضي إذا لم يكن موجوداً
        cursor.execute("SELECT COUNT(*) as count FROM users WHERE username = 'admin'")
        if cursor.fetchone()[0] == 0:
            cursor.execute('''
                INSERT INTO users (username, password_hash, full_name, role, phone) 
                VALUES ('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'المدير العام', 'admin', '0123456789')
            ''')
        
        # جدول المرضى
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patients(
                patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT,
                date_of_birth DATE,
                gender TEXT NOT NULL CHECK(gender IN ('ذكر', 'أنثى')),
                blood_type TEXT DEFAULT 'غير معروف' CHECK(blood_type IN ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-', 'غير معروف')),
                allergies TEXT,
                medical_notes TEXT,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by INTEGER,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول العلاجات
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS treatments (
                treatment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                treatment_name TEXT NOT NULL,
                description TEXT,
                base_price REAL NOT NULL DEFAULT 0.00,
                duration_minutes INTEGER DEFAULT 30,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # إضافة العلاجات الافتراضية
        cursor.execute("SELECT COUNT(*) as count FROM treatments")
        if cursor.fetchone()[0] == 0:
            treatments = [
                ('حشو عادي', 'حشو الأسنان بمادة الكومبوزيت', 200.00, 30),
                ('حشو عصب', 'علاج جذور وحشو العصب', 800.00, 60),
                ('خلع سن', 'خلع سن عادي', 150.00, 20),
                ('خلع جراحي', 'خلع ضرس العقل أو خلع جراحي', 500.00, 45),
                ('تنظيف وتلميع', 'تنظيف الجير وتلميع الأسنان', 300.00, 30),
                ('تبييض', 'تبييض الأسنان بالليزر', 1500.00, 60),
                ('تقويم شهري', 'جلسة متابعة تقويم', 400.00, 30),
                ('تركيب تاج', 'تركيب تاج (كراون)', 2000.00, 60),
                ('زراعة سن', 'زراعة سن واحد', 5000.00, 90),
                ('فينير', 'عدسات الأسنان (فينير)', 3000.00, 90)
            ]
            cursor.executemany('''
                INSERT INTO treatments (treatment_name, description, base_price, duration_minutes)
                VALUES (?, ?, ?, ?)
            ''', treatments)
        
        # جدول المواعيد
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS appointments (
                appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                doctor_id INTEGER,
                appointment_date DATE NOT NULL,
                start_time TIME NOT NULL,
                end_time TIME NOT NULL,
                status TEXT DEFAULT 'محجوز' CHECK(status IN ('محجوز', 'مكتمل', 'ملغي', 'متأخر')),
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by INTEGER,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (doctor_id) REFERENCES users(user_id) ON DELETE SET NULL,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول الجلسات
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions(
                session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                appointment_id INTEGER,
                session_number INTEGER NOT NULL DEFAULT 1,
                total_session INTEGER NOT NULL DEFAULT 1,
                session_date DATE NOT NULL,
                status TEXT DEFAULT 'مكتملة' CHECK(status IN ('مكتملة', 'ملغاة', 'مؤجلة')),
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول الخدمات المقدمة
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS services (
                service_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                treatment_id INTEGER NOT NULL,
                appointment_id INTEGER,
                session_id INTEGER,
                tooth_number TEXT,
                quantity INTEGER DEFAULT 1,
                unit_price REAL NOT NULL,
                total_price REAL NOT NULL,
                service_date DATE NOT NULL,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by INTEGER,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (treatment_id) REFERENCES treatments(treatment_id) ON DELETE RESTRICT,
                FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE SET NULL,
                FOREIGN KEY (session_id) REFERENCES sessions(session_id) ON DELETE SET NULL,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول المدفوعات
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                service_id INTEGER,
                amount REAL NOT NULL,
                payment_method TEXT DEFAULT 'نقدي' CHECK(payment_method IN ('نقدي', 'بطاقة', 'تحويل', 'آجل')),
                payment_date DATE NOT NULL,
                receipt_number TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by INTEGER,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (service_id) REFERENCES services(service_id) ON DELETE SET NULL,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول التاريخ الطبي
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS medical_history (
                history_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                record_date DATE NOT NULL,
                diagnosis TEXT,
                symptoms TEXT,
                treatment_plan TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by INTEGER,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول الصور والأشعة
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS images (
                image_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                image_path TEXT NOT NULL,
                image_type TEXT DEFAULT 'صورة' CHECK(image_type IN ('أشعة', 'صورة', 'مستند')),
                upload_date DATE NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                uploaded_by INTEGER,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
                FOREIGN KEY (uploaded_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        # جدول النسخ الاحتياطية
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS backups (
                backup_id INTEGER PRIMARY KEY AUTOINCREMENT,
                backup_filename TEXT NOT NULL,
                backup_path TEXT NOT NULL,
                backup_date DATETIME NOT NULL,
                size_mb REAL,
                notes TEXT,
                created_by INTEGER,
                FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        ''')
        
        self._connection.commit()
        cursor.close()
    
    def get_connection(self):
        if self._connection is None:
            self.connect()
        return self._connection

    def close(self):
        if self._connection:
            self._connection.close()
            print("✅ تم إغلاق اتصال قاعدة البيانات بنجاح")


    def execute_query(self, query, params=None, fetch_one=False, fetch_all=False):
        """
        تنفيذ استعلام SQL
        
        Args:
            query: الاستعلام SQL
            params: المعاملات (للحماية من SQL Injection)
            fetch_one: إرجاع نتيجة واحدة
            fetch_all: إرجاع جميع النتائج
        
        Returns:
            النتائج أو None في حالة الخطأ
        """
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch_one:
                row = cursor.fetchone()
                result = dict(row) if row else None
            elif fetch_all:
                rows = cursor.fetchall()
                result = [dict(row) for row in rows]
            else:
                connection.commit()
                result = cursor.lastrowid
            
            cursor.close()
            return result
        
        except Exception as e:
            print(f"❌ خطأ في تنفيذ الاستعلام: {e}")
            return None

# إنشاء نسخة واحدة للاستخدام في كل التطبيق
db = DBConnection()
