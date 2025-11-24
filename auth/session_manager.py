# إدارة الجلسات
"""
إدارة جلسات المستخدمين
User Session Manager
"""

from typing import Optional
from models.user_model import User


class SessionManager:
    """مدير جلسات المستخدمين"""
    
    _instance = None
    _current_user: Optional[User] = None
    
    def __new__(cls):
        """Singleton pattern - جلسة واحدة فقط"""
        if cls._instance is None:
            cls._instance = super(SessionManager, cls).__new__(cls)
        return cls._instance
    
    def login(self, user: User):
        """
        تسجيل دخول المستخدم
        
        Args:
            user: كائن المستخدم
        """
        self._current_user = user
        print(f"✅ تم تسجيل الدخول: {user.full_name} ({user.get_role_name_arabic()})")
    
    def logout(self):
        """تسجيل خروج المستخدم"""
        if self._current_user:
            print(f"✅ تم تسجيل الخروج: {self._current_user.full_name}")
        self._current_user = None
    
    def is_logged_in(self):
        """التحقق من تسجيل الدخول"""
        return self._current_user is not None
    
    def get_current_user(self) -> Optional[User]:
        """الحصول على المستخدم الحالي"""
        return self._current_user
    
    def has_permission(self, permission):
        """التحقق من صلاحية المستخدم الحالي"""
        if not self.is_logged_in():
            return False
        return self._current_user.has_permission(permission)


# إنشاء نسخة واحدة للاستخدام في كل التطبيق
session = SessionManager()