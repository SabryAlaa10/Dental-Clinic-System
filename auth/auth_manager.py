# منطق المصادقة
"""
مدير المصادقة (Authentication Manager)
Handles user authentication and validation
"""

from typing import Optional, Tuple
from utils.db_connection import db
from utils.password_hasher import PasswordHasher
from models.user_model import User
from auth.session_manager import session


class AuthManager:
    """مدير عمليات المصادقة"""
    
    @staticmethod
    def authenticate(username: str, password: str) -> Tuple[bool, Optional[User], str]:
        """
        المصادقة على المستخدم
        
        Args:
            username: اسم المستخدم
            password: كلمة المرور
        
        Returns:
            (نجح؟, المستخدم, رسالة)
        """
        # التحقق من المدخلات
        if not username or not password:
            return False, None, "يرجى إدخال اسم المستخدم وكلمة المرور"
        
        # البحث عن المستخدم في قاعدة البيانات
        query = """
            SELECT user_id, username, password_hash, full_name, role, 
                   phone, email, is_active, created_at
            FROM users
            WHERE username = ?
        """
        
        user_data = db.execute_query(query, (username,), fetch_one=True)
        
        if not user_data:
            return False, None, "اسم المستخدم أو كلمة المرور غير صحيحة"
        
        # التحقق من حالة المستخدم
        if not user_data['is_active']:
            return False, None, "هذا الحساب معطل. يرجى الاتصال بالمدير"
        
        # التحقق من كلمة المرور
        if not PasswordHasher.verify_password(password, user_data['password_hash']):
            return False, None, "اسم المستخدم أو كلمة المرور غير صحيحة"
        
        # إنشاء كائن المستخدم
        user = User(
            user_id=user_data['user_id'],
            username=user_data['username'],
            full_name=user_data['full_name'],
            role=user_data['role'],
            phone=user_data['phone'],
            email=user_data['email'],
            is_active=user_data['is_active'],
            created_at=user_data['created_at']
        )
        
        # تسجيل الدخول في الجلسة
        session.login(user)
        
        return True, user, "تم تسجيل الدخول بنجاح"
    
    @staticmethod
    def logout():
        """تسجيل خروج المستخدم الحالي"""
        session.logout()
    
    @staticmethod
    def change_password(user_id: int, old_password: str, new_password: str) -> Tuple[bool, str]:
        """
        تغيير كلمة المرور
        
        Args:
            user_id: معرف المستخدم
            old_password: كلمة المرور القديمة
            new_password: كلمة المرور الجديدة
        
        Returns:
            (نجح؟, رسالة)
        """
        # التحقق من المدخلات
        if len(new_password) < 6:
            return False, "كلمة المرور يجب أن تكون 6 أحرف على الأقل"
        
        # الحصول على كلمة المرور الحالية
        query = "SELECT password_hash FROM users WHERE user_id = ?"
        result = db.execute_query(query, (user_id,), fetch_one=True)
        
        if not result:
            return False, "المستخدم غير موجود"
        
        # التحقق من كلمة المرور القديمة
        if not PasswordHasher.verify_password(old_password, result['password_hash']):
            return False, "كلمة المرور القديمة غير صحيحة"
        
        # تشفير وتحديث كلمة المرور الجديدة
        new_hashed = PasswordHasher.hash_password(new_password)
        update_query = "UPDATE users SET password_hash = ? WHERE user_id = ?"
        
        if db.execute_query(update_query, (new_hashed, user_id)):
            return True, "تم تغيير كلمة المرور بنجاح"
        else:
            return False, "حدث خطأ أثناء تغيير كلمة المرور"
