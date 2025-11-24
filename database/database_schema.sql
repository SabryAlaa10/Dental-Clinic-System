-- إنشاء قاعدة البيانات
CREATE DATABASE IF NOT EXISTS dental_clinic 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- استخدام قاعدة البيانات
USE dental_clinic;

-- جدول المستخدمين
CREATE table users(
	user_id INT AUTO_INCREMENT PRIMARY KEY,
    username varchar(50) unique NOT null,
    password_hash varchar(255) NOT NULL,
    full_name varchar(100) NOT NULL,
    role ENUM('admin', 'doctor', 'receptionist') NOT NULL DEFAULT 'receptionist',
    phone varchar(20),
    email varchar(100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    
    -- إدراج المستخدم الافتراضي (admin) مع كلمة مرور مشفرة
    -- كلمة المرور: admin123
    -- الهاش: 240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9
    INSERT INTO users (username, password_hash, full_name, role, phone) 
	VALUES ('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'المدير العام', 'admin', '0123456789');
    
    SHOW tables;
    select * from users;
    
    -- جدول المرضى
CREATE TABLE patients(
	patient_id INT auto_increment primary key,
    full_name varchar(100) NOT NULL,
    phone varchar(20) NOT NULL,
    address varchar(255),
    date_of_birth DATE,
    gender ENUM('ذكر', 'أنثى') NOT NULL,
    blood_type ENUM('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-', 'غير معروف') DEFAULT 'غير معروف',
    allergies TEXT,
    medical_notes TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
)ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_patient_name ON patients(full_name);
CREATE INDEX idx_patient_phone ON patients(phone);

select * from patients;

-- جدول العلاجات
create table treatments (
	treatment_id INT auto_increment primary key,
    treatment_name varchar(100) NOT NULL,
    description TEXT,
    base_price decimal(10 , 2) NOT NULL default 0.00,
    duration_minutes INT default 30,
    is_active boolean default TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
	) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
	
    INSERT INTO treatments (treatment_name, description, base_price, duration_minutes) VALUES
('حشو عادي', 'حشو الأسنان بمادة الكومبوزيت', 200.00, 30),
('حشو عصب', 'علاج جذور وحشو العصب', 800.00, 60),
('خلع سن', 'خلع سن عادي', 150.00, 20),
('خلع جراحي', 'خلع ضرس العقل أو خلع جراحي', 500.00, 45),
('تنظيف وتلميع', 'تنظيف الجير وتلميع الأسنان', 300.00, 30),
('تبييض', 'تبييض الأسنان بالليزر', 1500.00, 60),
('تقويم شهري', 'جلسة متابعة تقويم', 400.00, 30),
('تركيب تاج', 'تركيب تاج (كراون)', 2000.00, 60),
('زراعة سن', 'زراعة سن واحد', 5000.00, 90),
('فينير', 'عدسات الأسنان (فينير)', 3000.00, 90);

select * from treatments;

-- جدول المواعيد
CREATE TABLE appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT,
    appointment_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    status ENUM('محجوز', 'مكتمل', 'ملغي', 'متأخر') DEFAULT 'محجوز',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES users(user_id) ON DELETE SET NULL,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- فهرس للبحث السريع حسب التاريخ
CREATE INDEX idx_appointment_date ON appointments(appointment_date);
CREATE INDEX idx_appointment_status ON appointments(status);

select * from appointments;

-- جدول الجلسات
create table sessions(
	session_id INT auto_increment primary key,
    patient_id INT NOT NULL,
    appointment_id INT,
    session_number INT NOT NULL default 1,
    total_session INT NOT NULL default 1,
    session_date date NOT NULL,
     status ENUM('مكتملة', 'ملغاة', 'مؤجلة') DEFAULT 'مكتملة',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE SET NULL
	) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    
    select * from sessions;
    
    
-- جدول الخدمات المقدمة
CREATE TABLE services (
    service_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    treatment_id INT NOT NULL,
    appointment_id INT,
    session_id INT,
    tooth_number VARCHAR(10),
    quantity INT DEFAULT 1,
    unit_price DECIMAL(10, 2) NOT NULL,
    total_price DECIMAL(10, 2) NOT NULL,
    service_date DATE NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (treatment_id) REFERENCES treatments(treatment_id) ON DELETE RESTRICT,
    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id) ON DELETE SET NULL,
    FOREIGN KEY (session_id) REFERENCES sessions(session_id) ON DELETE SET NULL,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- فهرس للبحث السريع
CREATE INDEX idx_service_date ON services(service_date);
CREATE INDEX idx_service_patient ON services(patient_id);

-- جدول المدفوعات
create table payments (
	payment_id INT auto_increment primary key,
    patient_id INT NOT NULL,
    service_id INT,
    amount decimal(10 , 2) NOT NULL,
    payment_method ENUM('نقدي', 'بطاقة', 'تحويل', 'آجل') DEFAULT 'نقدي',
    payment_date DATE NOT NULL,
    receipt_number varchar(50),
    notes text,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (service_id) REFERENCES services(service_id) ON DELETE SET NULL,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- فهرس للبحث السريع
CREATE INDEX idx_payment_date ON payments(payment_date);
CREATE INDEX idx_payment_patient ON payments(patient_id);

    
-- جدول التاريخ الطبي
CREATE TABLE medical_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    record_date DATE NOT NULL,
    diagnosis VARCHAR(255),
    symptoms TEXT,
    treatment_plan TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- جدول الصور والأشعة
CREATE TABLE images (
    image_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    image_path VARCHAR(500) NOT NULL,
    image_type ENUM('أشعة', 'صورة', 'مستند') DEFAULT 'صورة',
    upload_date DATE NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    uploaded_by INT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (uploaded_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- جدول النسخ الاحتياطية
CREATE TABLE backups (
    backup_id INT AUTO_INCREMENT PRIMARY KEY,
    backup_filename VARCHAR(255) NOT NULL,
    backup_path VARCHAR(500) NOT NULL,
    backup_date DATETIME NOT NULL,
    size_mb DECIMAL(10, 2),
    notes TEXT,
    created_by INT,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- عرض جميع الجداول
SHOW TABLES;

-- عرض بنية كل جدول
DESCRIBE users;
DESCRIBE patients;
DESCRIBE treatments;
DESCRIBE appointments;
DESCRIBE sessions;
DESCRIBE services;
DESCRIBE payments;
DESCRIBE medical_history;
DESCRIBE images;
DESCRIBE backups;