"""
تشغيل كل خطوات المشروع بالترتيب.

التشغيل:  python run_all.py
للإعادة:  python run_all.py --force
"""
import sys

import step1_audio
import step2_subtitles
import step3_video
import step4_shorts


def main():
    steps = [("الصوت", step1_audio), ("الترجمة", step2_subtitles),
             ("الفيديو", step3_video), ("الشورتس", step4_shorts)]
    for name, mod in steps:
        print("\n=== " + name + " ===")
        mod.main()
    print("\nخلصت. الفيديو في 05_video.mp4 والشورتس في مجلد 06_shorts")


if __name__ == "__main__":
    main()
