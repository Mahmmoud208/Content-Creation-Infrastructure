# ==========================================================
#  إعدادات المشروع
#  عدّل القيم اللي تحت بس. مش محتاج تفهم باقي الملفات.
# ==========================================================
import os

# 1) اسم المشروع (يتعمل مجلد بنفس الاسم جانب الملفات دي)
PROJECT = "episode_01"

# 2) مكان المشروع. سيبه فاضي = يبقى جانب ملفات القوالب دي
BASE_DIR = ""

# 3) اسم ملف السكريبت (سطر لكل جملة)
SCRIPT_FILE = "01_script.txt"

# 4) الصوت — شوف الأصوات المتاحة بـ:  edge-tts --list-voices
VOICE = "ar-EG-SalmaNeural"
RATE = "+0%"

# 5) موديل تفريغ الكلام (tiny / base / small / medium / large)
WHISPER_MODEL = "small"

# 6) مقاس الفيديو: 1080x1920 للشورتس والريلز، 1920x1080 للفيديو العادي
WIDTH = 1080
HEIGHT = 1920

# 7) حرق الترجمة جوه الفيديو؟
BURN_SUBTITLES = True
SUBTITLE_FONT = "Arial"
SUBTITLE_SIZE = 22

# 8) الشورتس: وقت البداية لكل شورت + طول الشورت بالثواني
SHORTS = ["00:00:15", "00:02:30"]
SHORT_SECONDS = 40

# ---------------- من هنا لتحت متغيّرش ----------------
BASE = BASE_DIR or os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, PROJECT)

def path(name):
    """مسار ملف جوه مجلد المشروع"""
    return os.path.join(ROOT, name)
