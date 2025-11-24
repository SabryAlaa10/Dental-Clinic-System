# تشفير كلمات المرور
"""
وحدة تشفير كلمات المرور
Password Hashing & Verification
"""

import hashlib

class PasswordHasher:
    @staticmethod
    def hash_password(password: str) -> str:
        """تشفير كلمة المرور باستخدام SHA-256"""
        sha_signature = hashlib.sha256(password.encode()).hexdigest()
        return sha_signature
    
    @staticmethod
    def verify_password(provided_password: str, stored_password_hash: str) -> bool:
        """التحقق من كلمة المرور المقدمة مقابل كلمة المرور المخزنة"""
        return PasswordHasher.hash_password(provided_password) == stored_password_hash
    
        
