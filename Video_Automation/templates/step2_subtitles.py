"""
الخطوة 2: طلوع ملف الترجمة من الصوت باستخدام Whisper.

التشغيل:  python step2_subtitles.py
للإعادة:  python step2_subtitles.py --force
"""
import os
import subprocess
import sys

import config as C


def main():
    force = "--force" in sys.argv
    out = C.path("03_subtitles.srt")
    audio = C.path("02_voice_clean.mp3")
    if not os.path.exists(audio):
        audio = C.path("02_voice.mp3")
    if not os.path.exists(audio):
        sys.exit("مش لاقي ملف الصوت. شغّل الأول: python step1_audio.py")

    if os.path.exists(out) and not force:
        print("الترجمة موجودة بالفعل:", out)
        return

    print("بنجهز الترجمة... (أول مرة بينزّل الموديل، فبياخد وقت)")
    try:
        subprocess.run(["whisper", os.path.basename(audio),
                        "--language", "Arabic",
                        "--model", C.WHISPER_MODEL,
                        "--output_format", "srt",
                        "--output_dir", "."], check=True, cwd=C.ROOT)
    except FileNotFoundError:
        sys.exit("whisper مش متثبت. اكتب: pip install openai-whisper")
    except subprocess.CalledProcessError as e:
        sys.exit("whisper فشل (كود " + str(e.returncode) + ")")

    # whisper بيسمّي الملف بنفس اسم الصوت، فنغيّره للاسم المنظّم
    made = C.path(os.path.splitext(os.path.basename(audio))[0] + ".srt")
    if os.path.exists(made):
        os.replace(made, out)
    print("تم إنشاء الترجمة:", out)
    print("راجعها في Subtitle Edit لو فيها غلط، وبعدها شغّل step3_video.py")


if __name__ == "__main__":
    main()
