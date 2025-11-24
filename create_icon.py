"""
إنشاء أيقونة احترافية لعيادة الأسنان
Creates a professional dental clinic icon
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_dental_icon():
    """إنشاء أيقونة عيادة الأسنان"""
    
    # إنشاء صورة بخلفية شفافة
    size = 256
    image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # رسم دائرة زرقاء (خلفية)
    circle_color = (137, 180, 250, 255)  # لون أزرق من الثيم
    circle_margin = 10
    draw.ellipse(
        [circle_margin, circle_margin, size - circle_margin, size - circle_margin],
        fill=circle_color,
        outline=(122, 162, 247, 255),
        width=8
    )
    
    # رسم السن (شكل بسيط ومميز)
    # الجزء العلوي - التاج
    crown_color = (255, 255, 255, 255)
    crown_top = size * 0.25
    crown_bottom = size * 0.55
    crown_left = size * 0.30
    crown_right = size * 0.70
    
    # رسم شكل السن (مستطيل مستدير للتاج)
    draw.rounded_rectangle(
        [crown_left, crown_top, crown_right, crown_bottom],
        radius=15,
        fill=crown_color,
        outline=(200, 200, 200, 255),
        width=3
    )
    
    # رسم الجذور (مثلثات صغيرة)
    root_top = crown_bottom - 5
    root_bottom = size * 0.75
    
    # جذر أيسر
    left_root = [
        (crown_left + 15, root_top),
        (crown_left + 5, root_bottom),
        (crown_left + 30, root_bottom)
    ]
    draw.polygon(left_root, fill=crown_color, outline=(200, 200, 200, 255))
    
    # جذر أيمن
    right_root = [
        (crown_right - 15, root_top),
        (crown_right - 30, root_bottom),
        (crown_right - 5, root_bottom)
    ]
    draw.polygon(right_root, fill=crown_color, outline=(200, 200, 200, 255))
    
    # إضافة لمعة على السن (تأثير بصري)
    shine_color = (255, 255, 255, 180)
    shine_size = 25
    shine_x = crown_left + 20
    shine_y = crown_top + 15
    draw.ellipse(
        [shine_x, shine_y, shine_x + shine_size, shine_y + shine_size],
        fill=shine_color
    )
    
    # حفظ الأيقونة بأحجام مختلفة
    sizes = [16, 32, 48, 64, 128, 256]
    icon_path = os.path.join(os.path.dirname(__file__), 'assets', 'dental_icon.ico')
    
    # إنشاء مجلد assets إذا لم يكن موجوداً
    os.makedirs(os.path.join(os.path.dirname(__file__), 'assets'), exist_ok=True)
    
    # إنشاء قائمة بالصور بأحجام مختلفة
    images = []
    for icon_size in sizes:
        resized = image.resize((icon_size, icon_size), Image.Resampling.LANCZOS)
        images.append(resized)
    
    # حفظ كملف .ico
    images[0].save(
        icon_path,
        format='ICO',
        sizes=[(s, s) for s in sizes],
        append_images=images[1:]
    )
    
    # حفظ أيضاً كصورة PNG
    png_path = os.path.join(os.path.dirname(__file__), 'assets', 'dental_icon.png')
    image.save(png_path, 'PNG')
    
    print(f"✅ تم إنشاء الأيقونة بنجاح!")
    print(f"📁 موقع ملف .ico: {icon_path}")
    print(f"📁 موقع ملف .png: {png_path}")
    
    return icon_path

if __name__ == '__main__':
    try:
        create_dental_icon()
    except ImportError:
        print("⚠️ يجب تثبيت مكتبة Pillow أولاً:")
        print("   pip install Pillow")
    except Exception as e:
        print(f"❌ خطأ في إنشاء الأيقونة: {e}")
