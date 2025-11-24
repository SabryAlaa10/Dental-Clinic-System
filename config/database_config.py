# إعدادات الاتصال بقاعدة البيانات
import os

class databaseConfig:
    # استخدام SQLite بدلاً من MySQL
    DB_TYPE = 'sqlite'  # يمكن تغييره إلى 'mysql' عند الحاجة
    
    # إعدادات SQLite
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'dental_clinic.db')
    
    # إعدادات MySQL (في حالة الرجوع لـ MySQL)
    DB_HOST = 'localhost'
    DB_port = 3306
    DB_USER = 'root'
    DB_PASSWORD = ''
    DB_NAME = 'dental_clinic'
    DB_CHARSET = 'utf8mb4'

    @staticmethod
    def get_db_connection():
        if databaseConfig.DB_TYPE == 'sqlite':
            return {
                'database': databaseConfig.DB_PATH
            }
        else:
            return {
                'host': databaseConfig.DB_HOST,
                'port': databaseConfig.DB_port,
                'user': databaseConfig.DB_USER,
                'password': databaseConfig.DB_PASSWORD,
                'database': databaseConfig.DB_NAME,
                'charset': databaseConfig.DB_CHARSET
            }