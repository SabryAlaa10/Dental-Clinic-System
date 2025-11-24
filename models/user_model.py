# نموذج بيانات المستخدم
"""
نموذج بيانات المستخدم
User Data Model
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass

class User:
    user_id: int
    username: str
    full_name: str
    role: str # # admin, doctor, receptionist
    phone: Optional[str] = None
    email: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    
    def __post_init__(self):
        if self.role not in ['admin', 'doctor', 'receptionist']:
            raise ValueError("الدور يجب أن يكون 'admin' أو 'doctor' أو 'receptionist'")
    
    def has_permission(self, permission: str) -> bool:
        """التحقق من أذونات المستخدم بناءً على دوره"""
        role_permissions = {
            'admin': ['manage_users', 'manage_patients', 'manage_appointments',
                      'manage_treatments', 'manage_billing', 'view_reports',
                      'manage_settings', 'backup_restore'],
            'doctor': ['manage_patients', 'manage_appointments', 'manage_treatments',
                       'view_reports'],
            'receptionist': ['schedule_appointments', 'manage_patients','manage_billing']
        }
        return permission in role_permissions.get(self.role, [])
    
    def get_role_name_arabic(self):
        """الحصول على اسم الدور بالعربي"""
        role_names = {
            'admin': 'مدير النظام',
            'doctor': 'طبيب',
            'receptionist': 'موظف استقبال'
        }
        return role_names.get(self.role, 'غير محدد')