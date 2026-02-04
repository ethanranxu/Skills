import matplotlib.pyplot as plt
import platform
from matplotlib import font_manager

def configure_chinese_font():
    """
    Configures Matplotlib to use a Chinese-compatible font based on the OS.
    Returns the font name being used.
    """
    system = platform.system()
    font_name = None
    
    # Common Chinese fonts list
    font_lists = [
        'Microsoft YaHei', 'SimHei', 'SimSun', # Windows
        'PingFang SC', 'Arial Unicode MS', 'Heiti TC', # Mac
        'WenQuanYi Micro Hei', 'Droid Sans Fallback' # Linux
    ]
    
    # Check what's available
    available_fonts = set(f.name for f in font_manager.fontManager.ttflist)
    
    for font in font_lists:
        if font in available_fonts:
            font_name = font
            break
            
    # Fallback logic if exact match not found
    if not font_name:
        # Try to find any font containing 'Hei' or 'Sun'
        for f in available_fonts:
            if 'Hei' in f or 'Sun' in f or 'Song' in f:
                font_name = f
                break
    
    if font_name:
        plt.rcParams['font.sans-serif'] = [font_name]
        plt.rcParams['axes.unicode_minus'] = False # Solve minus sign issue
        return font_name
    else:
        print("Warning: No Chinese font found. Charts may display tofu boxes.")
        return "Default"
