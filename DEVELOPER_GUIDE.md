# 👨‍💻 Developer Guide - Dental Clinic Management System

## For Developers Only

This guide is for developers who want to modify, extend, or understand the codebase.

---

## 🏗️ Project Architecture

### Design Pattern
- **MVC-like** architecture
- Separation of concerns (UI, Logic, Data)
- Modular design for easy maintenance

### Directory Structure
```
dental-clinic-system/
├── auth/           # Authentication & Sessions
├── config/         # Configuration
├── database/       # SQLite Database
├── models/         # Data Models
├── ui/             # User Interface (8 pages)
└── utils/          # Utilities
```

---

## 🔧 Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Language | Python 3.12 | Core language |
| GUI | PyQt5 5.15+ | Desktop UI framework |
| Database | SQLite 3 | Embedded database |
| Security | bcrypt | Password hashing |
| Build | PyInstaller | Create .exe |

---

## 📦 Dependencies

```bash
pip install PyQt5>=5.15.0
pip install bcrypt>=4.0.0
pip install pyinstaller>=6.0.0
```

---

## 🚀 Development Setup

### 1. Clone/Download Project
```bash
git clone <repository>
cd dental-clinic-system
```

### 2. Create Virtual Environment (Optional)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python main.py
```

---

## 📝 Code Structure

### Authentication Layer (`auth/`)

**auth_manager.py**
- `login(username, password)` - Authenticate user
- Returns user object or None

**session_manager.py**
- `create_session(user)` - Create session
- `get_current_user()` - Get logged-in user
- `end_session()` - Logout

### Configuration (`config/`)

**database_config.py**
- `DB_TYPE = 'sqlite'` - Database type
- `get_db_connection()` - Returns DB path/config

### Database Layer (`utils/`)

**db_connection.py**
- `get_connection()` - Get DB connection
- `_initialize_database()` - Create tables & defaults
- Auto-initializes on first run

**password_hasher.py**
- `hash_password(password)` - Hash with bcrypt
- `verify_password(password, hash)` - Verify password

### UI Layer (`ui/`)

**theme.py**
- `AppTheme.get_stylesheet()` - Global stylesheet
- Catppuccin Mocha color palette

**Pages (8 total):**
1. `login_window.py` - Login screen
2. `main_window.py` - Main dashboard
3. `patients_page.py` - Patient management
4. `appointments_page.py` - Appointment scheduling
5. `services_page.py` - Treatment management
6. `billing_page.py` - Payment tracking
7. `reports_page.py` - Statistics & reports
8. `settings_page.py` - Settings & backup

---

## 🗄️ Database Schema

### 10 Tables:

1. **users** - System users
   - id, username, password, full_name, role, active

2. **patients** - Patient records
   - id, name, phone, gender, birth_date, blood_type, address, allergies, notes

3. **doctors** - Doctor information
   - id, user_id, specialization, license_number

4. **treatments** - Available treatments
   - id, name, description, base_price, duration, active

5. **appointments** - Scheduled appointments
   - id, patient_id, doctor_id, date, start_time, end_time, status, notes

6. **services** - Provided services
   - id, patient_id, treatment_id, date, price, notes

7. **payments** - Payment records
   - id, patient_id, amount, method_id, date, receipt_number, notes

8. **payment_methods** - Payment types
   - id, name, description

9. **backup_logs** - Backup history
   - id, backup_date, filename, size, created_by

10. **audit_logs** - System audit trail
    - id, user_id, action, table_name, record_id, timestamp

---

## 🎨 Theming System

### Catppuccin Mocha Palette

```python
COLORS = {
    'base': '#1e1e2e',      # Main background
    'mantle': '#181825',    # Secondary background
    'surface0': '#313244',  # Surface
    'text': '#cdd6f4',      # Main text
    'blue': '#89b4fa',      # Primary color
    'green': '#a6e3a1',     # Success
    'red': '#f38ba8',       # Error
    'yellow': '#f9e2af',    # Warning
    'mauve': '#cba6f7',     # Accent
}
```

### Applying Theme
```python
from ui.theme import AppTheme
widget.setStyleSheet(AppTheme.get_stylesheet())
```

---

## 🔐 Security Implementation

### Password Hashing
```python
# Hash password
hashed = password_hasher.hash_password("password123")

# Verify password
is_valid = password_hasher.verify_password("password123", hashed)
```

### Session Management
```python
# After login
session_manager.create_session(user)

# Get current user
user = session_manager.get_current_user()

# Logout
session_manager.end_session()
```

---

## 🛠️ Adding New Features

### 1. New Database Table

Edit `utils/db_connection.py`:
```python
def _initialize_database(conn):
    cursor = conn.cursor()
    
    # Add your table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS new_table (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
```

### 2. New UI Page

Create `ui/new_page.py`:
```python
from PyQt5.QtWidgets import QWidget, QVBoxLayout
from ui.theme import AppTheme

class NewPage(QWidget):
    def __init__(self, db, session):
        super().__init__()
        self.db = db
        self.session = session
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        self.setStyleSheet(AppTheme.get_stylesheet())
```

Add to `main_window.py`:
```python
from ui.new_page import NewPage

# In __init__
self.new_page = NewPage(self.db, self.session)
self.pages_widget.addWidget(self.new_page)
```

### 3. New Feature in Existing Page

Example - add button to `patients_page.py`:
```python
# Add button
export_btn = QPushButton("📊 Export")
export_btn.clicked.connect(self.export_patients)

# Add method
def export_patients(self):
    # Your export logic
    pass
```

---

## 🧪 Testing

### Manual Testing Checklist

- [ ] Login with correct credentials
- [ ] Login with wrong credentials
- [ ] Add new patient
- [ ] Search patient
- [ ] Edit patient
- [ ] Delete patient
- [ ] Book appointment
- [ ] View calendar
- [ ] Add treatment
- [ ] Record payment
- [ ] View reports
- [ ] Change password
- [ ] Create backup

### Database Testing
```python
import sqlite3

conn = sqlite3.connect('database/dental_clinic.db')
cursor = conn.cursor()

# Check table
cursor.execute("SELECT * FROM patients")
print(cursor.fetchall())

conn.close()
```

---

## 📦 Building for Distribution

### Method 1: Using build_exe.py
```bash
python build_exe.py
```

### Method 2: Manual PyInstaller
```bash
pyinstaller --name=DentalClinic --windowed --onefile --clean main.py
```

### Method 3: Using .spec file
```bash
pyinstaller DentalClinic.spec
```

---

## 🐛 Debugging

### Enable Console Output
Edit `build_exe.py` or `.spec`:
```python
exe = EXE(
    ...
    console=True,  # Change to True
    ...
)
```

### Print Debug Info
```python
import sys
print(f"Python: {sys.version}", file=sys.stderr)
print(f"DB Path: {db_path}", file=sys.stderr)
```

### Check Database
```python
# In any module
def debug_db():
    conn = sqlite3.connect('database/dental_clinic.db')
    cursor = conn.cursor()
    
    # List tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    print("Tables:", cursor.fetchall())
    
    conn.close()
```

---

## 📊 Performance Optimization

### Database
```python
# Use indexes
cursor.execute("CREATE INDEX idx_patient_name ON patients(name)")

# Use transactions for bulk operations
conn.execute("BEGIN TRANSACTION")
# ... multiple operations
conn.execute("COMMIT")
```

### UI
```python
# Lazy loading for large tables
self.table.setRowCount(0)  # Clear first
for row in data[:100]:  # Load first 100
    # ... add row

# Use QTimer for heavy operations
from PyQt5.QtCore import QTimer
QTimer.singleShot(100, self.load_data)
```

---

## 🔄 Database Migration

If you change schema:

1. **Create backup**
```python
shutil.copy('dental_clinic.db', 'dental_clinic_backup.db')
```

2. **Alter table**
```python
cursor.execute("ALTER TABLE patients ADD COLUMN email TEXT")
```

3. **Or recreate**
```python
# Export data
# Drop tables
# Recreate with new schema
# Import data
```

---

## 📝 Code Style

### Follow PEP 8
- Use 4 spaces for indentation
- Max line length: 100 characters
- Use snake_case for functions/variables
- Use PascalCase for classes

### Example
```python
class PatientManager:
    """Manage patient operations."""
    
    def __init__(self, db_connection):
        self.db = db_connection
        
    def add_patient(self, name, phone):
        """Add a new patient.
        
        Args:
            name: Patient full name
            phone: Contact phone number
            
        Returns:
            Patient ID if successful, None otherwise
        """
        # Implementation
        pass
```

---

## 🚀 Deployment Checklist

Before releasing:

- [ ] All features tested
- [ ] No console errors
- [ ] Database auto-creates
- [ ] Backup works
- [ ] Password change works
- [ ] All pages functional
- [ ] Build as .exe succeeds
- [ ] .exe runs on clean Windows
- [ ] README.txt included
- [ ] USER_GUIDE.md included

---

## 🤝 Contributing

### Git Workflow
```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push and create PR
git push origin feature/new-feature
```

### Commit Messages
- Use clear, descriptive messages
- Start with verb (Add, Fix, Update, Remove)
- Examples:
  - `Add patient export feature`
  - `Fix appointment calendar bug`
  - `Update UI theme colors`

---

## 📚 Useful Resources

- [PyQt5 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [PyInstaller Manual](https://pyinstaller.org/en/stable/)
- [Python bcrypt](https://github.com/pyca/bcrypt/)

---

## 📞 Developer Support

For development questions:
- Check code comments
- Review existing implementations
- Consult documentation files

---

**Happy Coding! 🚀**

© 2025 Dental Clinic Management System
