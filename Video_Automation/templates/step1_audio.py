"""
الخطوة 1: تحويل السكريبت لصوت، وبعدها تنظيف الصوت.

التشغيل:  python step1_audio.py
للإعادة:  python step1_audio.py --force
"""
import os
import subprocess
import sys

import config as C


def run(cmd, cwd=None):
    print(">>", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True, cwd=cwd)
    except FileNotFoundError:
        sys.exit("مش لاقي الأمر: " + cmd[0] + " — اتأكد إنه متثبت (شوف README في مجلد Audio)")
    except subprocess.CalledProcessError as e:
        sys.exit("الأمر فشل: " + " ".join(cmd) + " (كود " + str(e.returncode) + ")")


def main():
    force = "--force" in sys.argv
    script = C.path(C.SCRIPT_FILE)
    voice = C.path("02_voice.mp3")
    clean = C.path("02_voice_clean.mp3")

    if not os.path.exists(script):
        sys.exit("مش لاقي ملف السكريبت: " + script + "\nحط السكريبت في ملف اسمه " + C.SCRIPT_FILE)

    # 1) النص -> صوت
    if os.path.exists(voice) and not force:
        print("الصوت موجود بالفعل، مش هنعيد الشغل:", voice)
    else:
        run(["edge-tts", "--file", C.SCRIPT_FILE, "--voice", C.VOICE,
             "--rate", C.RATE, "--write-media", "02_voice.mp3"], cwd=C.ROOT)
        print("تم إنشاء الصوت:", voice)

    # 2) تنظيف وتوحيد مستوى الصوت
    if os.path.exists(clean) and not force:
        print("الصوت المنظف موجود بالفعل:", clean)
        return
    run(["ffmpeg", "-y", "-i", "02_voice.mp3",
         "-af", "highpass=f=80,lowpass=f=12000,loudnorm=I=-16:TP=-1.5:LRA=11",
         "-c:a", "libmp3lame", "-b:a", "192k", "02_voice_clean.mp3"], cwd=C.ROOT)
    print("تم التنظيف:", clean)


if __name__ == "__main__":
    main()
