"""
نظام الثيمات والألوان للتطبيق
Dark Mode Theme with Professional Colors
"""

class AppTheme:
    """ألوان وأنماط التطبيق"""
    
    # الألوان الأساسية - Dark Theme
    PRIMARY_BG = "#1e1e2e"          # خلفية رئيسية داكنة
    SECONDARY_BG = "#2a2a3e"        # خلفية ثانوية
    CARD_BG = "#313244"             # خلفية الكروت
    HOVER_BG = "#3a3a52"            # لون عند التحويم
    
    # ألوان النصوص
    TEXT_PRIMARY = "#cdd6f4"        # نص أساسي فاتح
    TEXT_SECONDARY = "#a6adc8"      # نص ثانوي
    TEXT_DISABLED = "#6c7086"       # نص معطل
    
    # ألوان مميزة
    ACCENT_BLUE = "#89b4fa"         # أزرق مميز
    ACCENT_GREEN = "#a6e3a1"        # أخضر للنجاح
    ACCENT_RED = "#f38ba8"          # أحمر للتحذير
    ACCENT_YELLOW = "#f9e2af"       # أصفر للتنبيهات
    ACCENT_PURPLE = "#cba6f7"       # بنفسجي
    ACCENT_TEAL = "#94e2d5"         # تركواز
    
    # ألوان الحدود
    BORDER_COLOR = "#45475a"        # لون الحدود
    BORDER_FOCUS = "#89b4fa"        # لون الحدود عند التركيز
    
    # ألوان الحالات
    SUCCESS = "#a6e3a1"
    WARNING = "#f9e2af"
    ERROR = "#f38ba8"
    INFO = "#89b4fa"
    
    @staticmethod
    def get_stylesheet():
        """الحصول على stylesheet كامل للتطبيق"""
        return f"""
        /* الإعدادات العامة */
        * {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-size: 11pt;
        }}
        
        QMainWindow, QDialog, QWidget {{
            background-color: {AppTheme.PRIMARY_BG};
            color: {AppTheme.TEXT_PRIMARY};
        }}
        
        /* الأزرار */
        QPushButton {{
            background-color: {AppTheme.ACCENT_BLUE};
            color: {AppTheme.PRIMARY_BG};
            border: none;
            border-radius: 8px;
            padding: 10px 20px;
            font-weight: bold;
            min-height: 35px;
        }}
        
        QPushButton:hover {{
            background-color: #7aa2f7;
        }}
        
        QPushButton:pressed {{
            background-color: #6890e8;
        }}
        
        QPushButton:disabled {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_DISABLED};
        }}
        
        /* أزرار خاصة */
        QPushButton[class="success"] {{
            background-color: {AppTheme.ACCENT_GREEN};
        }}
        
        QPushButton[class="danger"] {{
            background-color: {AppTheme.ACCENT_RED};
        }}
        
        QPushButton[class="warning"] {{
            background-color: {AppTheme.ACCENT_YELLOW};
            color: {AppTheme.PRIMARY_BG};
        }}
        
        /* حقول الإدخال */
        QLineEdit, QTextEdit, QPlainTextEdit {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 6px;
            padding: 8px 12px;
            selection-background-color: {AppTheme.ACCENT_BLUE};
        }}
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {{
            border: 2px solid {AppTheme.BORDER_FOCUS};
        }}
        
        QLineEdit:disabled, QTextEdit:disabled {{
            background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_DISABLED};
        }}
        
        /* القوائم المنسدلة */
        QComboBox {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 6px;
            padding: 8px 12px;
            min-height: 30px;
        }}
        
        QComboBox:hover {{
            border: 2px solid {AppTheme.BORDER_FOCUS};
        }}
        
        QComboBox::drop-down {{
            border: none;
            width: 30px;
        }}
        
        QComboBox::down-arrow {{
            image: none;
            border: 2px solid {AppTheme.TEXT_PRIMARY};
            width: 8px;
            height: 8px;
            border-top: none;
            border-left: none;
            transform: rotate(45deg);
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border: 2px solid {AppTheme.BORDER_COLOR};
            selection-background-color: {AppTheme.ACCENT_BLUE};
            selection-color: {AppTheme.PRIMARY_BG};
            padding: 5px;
        }}
        
        /* الجداول */
        QTableWidget {{
            background-color: {AppTheme.CARD_BG};
            alternate-background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_PRIMARY};
            gridline-color: {AppTheme.BORDER_COLOR};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 8px;
        }}
        
        QTableWidget::item {{
            padding: 8px;
        }}
        
        QTableWidget::item:selected {{
            background-color: {AppTheme.ACCENT_BLUE};
            color: {AppTheme.PRIMARY_BG};
        }}
        
        QHeaderView::section {{
            background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_PRIMARY};
            padding: 10px;
            border: none;
            border-bottom: 2px solid {AppTheme.ACCENT_BLUE};
            font-weight: bold;
        }}
        
        /* التسميات */
        QLabel {{
            color: {AppTheme.TEXT_PRIMARY};
            background-color: transparent;
        }}
        
        QLabel[class="title"] {{
            font-size: 24pt;
            font-weight: bold;
            color: {AppTheme.ACCENT_BLUE};
        }}
        
        QLabel[class="subtitle"] {{
            font-size: 16pt;
            font-weight: bold;
            color: {AppTheme.TEXT_PRIMARY};
        }}
        
        QLabel[class="section"] {{
            font-size: 14pt;
            font-weight: bold;
            color: {AppTheme.ACCENT_PURPLE};
            padding: 10px 0px;
        }}
        
        /* الـ GroupBox */
        QGroupBox {{
            background-color: {AppTheme.CARD_BG};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 8px;
            margin-top: 12px;
            padding-top: 15px;
            font-weight: bold;
            color: {AppTheme.ACCENT_BLUE};
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            subcontrol-position: top center;
            padding: 5px 15px;
            background-color: {AppTheme.CARD_BG};
            border-radius: 4px;
        }}
        
        /* أشرطة التمرير */
        QScrollBar:vertical {{
            background-color: {AppTheme.SECONDARY_BG};
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {AppTheme.ACCENT_BLUE};
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: #7aa2f7;
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            background-color: {AppTheme.SECONDARY_BG};
            height: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:horizontal {{
            background-color: {AppTheme.ACCENT_BLUE};
            border-radius: 6px;
            min-width: 20px;
        }}
        
        QScrollBar::handle:horizontal:hover {{
            background-color: #7aa2f7;
        }}
        
        /* التبويبات */
        QTabWidget::pane {{
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 8px;
            background-color: {AppTheme.CARD_BG};
        }}
        
        QTabBar::tab {{
            background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_SECONDARY};
            padding: 10px 20px;
            margin: 2px;
            border-radius: 6px;
        }}
        
        QTabBar::tab:selected {{
            background-color: {AppTheme.ACCENT_BLUE};
            color: {AppTheme.PRIMARY_BG};
            font-weight: bold;
        }}
        
        QTabBar::tab:hover:!selected {{
            background-color: {AppTheme.HOVER_BG};
        }}
        
        /* القوائم */
        QMenuBar {{
            background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border-bottom: 2px solid {AppTheme.BORDER_COLOR};
        }}
        
        QMenuBar::item:selected {{
            background-color: {AppTheme.ACCENT_BLUE};
            color: {AppTheme.PRIMARY_BG};
        }}
        
        QMenu {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 6px;
            padding: 5px;
        }}
        
        QMenu::item {{
            padding: 8px 25px;
            border-radius: 4px;
        }}
        
        QMenu::item:selected {{
            background-color: {AppTheme.ACCENT_BLUE};
            color: {AppTheme.PRIMARY_BG};
        }}
        
        /* CheckBox & RadioButton */
        QCheckBox, QRadioButton {{
            color: {AppTheme.TEXT_PRIMARY};
            spacing: 8px;
        }}
        
        QCheckBox::indicator, QRadioButton::indicator {{
            width: 18px;
            height: 18px;
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 4px;
            background-color: {AppTheme.CARD_BG};
        }}
        
        QCheckBox::indicator:checked, QRadioButton::indicator:checked {{
            background-color: {AppTheme.ACCENT_BLUE};
            border-color: {AppTheme.ACCENT_BLUE};
        }}
        
        /* SpinBox & DateEdit */
        QSpinBox, QDoubleSpinBox, QDateEdit, QTimeEdit, QDateTimeEdit {{
            background-color: {AppTheme.CARD_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 6px;
            padding: 8px;
        }}
        
        QSpinBox:focus, QDoubleSpinBox:focus, QDateEdit:focus {{
            border: 2px solid {AppTheme.BORDER_FOCUS};
        }}
        
        /* ProgressBar */
        QProgressBar {{
            background-color: {AppTheme.CARD_BG};
            border: 2px solid {AppTheme.BORDER_COLOR};
            border-radius: 8px;
            text-align: center;
            color: {AppTheme.TEXT_PRIMARY};
            min-height: 25px;
        }}
        
        QProgressBar::chunk {{
            background-color: {AppTheme.ACCENT_BLUE};
            border-radius: 6px;
        }}
        
        /* StatusBar */
        QStatusBar {{
            background-color: {AppTheme.SECONDARY_BG};
            color: {AppTheme.TEXT_PRIMARY};
            border-top: 2px solid {AppTheme.BORDER_COLOR};
        }}
        
        /* ToolBar */
        QToolBar {{
            background-color: {AppTheme.SECONDARY_BG};
            border: none;
            padding: 5px;
            spacing: 5px;
        }}
        
        QToolButton {{
            background-color: transparent;
            color: {AppTheme.TEXT_PRIMARY};
            border: none;
            border-radius: 6px;
            padding: 8px;
        }}
        
        QToolButton:hover {{
            background-color: {AppTheme.HOVER_BG};
        }}
        
        QToolButton:pressed {{
            background-color: {AppTheme.ACCENT_BLUE};
        }}
        
        /* MessageBox */
        QMessageBox {{
            background-color: {AppTheme.PRIMARY_BG};
        }}
        
        QMessageBox QLabel {{
            color: {AppTheme.TEXT_PRIMARY};
            min-width: 300px;
        }}
        
        QMessageBox QPushButton {{
            min-width: 80px;
        }}
        """
    
    @staticmethod
    def get_icon_color():
        """لون الأيقونات"""
        return AppTheme.ACCENT_BLUE
