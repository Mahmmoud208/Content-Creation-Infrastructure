"""
الخطوة 3: تجميع الصور + الصوت + الترجمة في فيديو واحد.

التشغيل:  python step3_video.py
للإعادة:  python step3_video.py --force
"""
import glob
import json
import os
import subprocess
import sys

import config as C

IMG_EXT = ("*.jpg", "*.jpeg", "*.png", "*.webp")


def audio_duration(name):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", name],
                         capture_output=True, text=True, cwd=C.ROOT)
    try:
        return float(json.loads(out.stdout)["format"]["duration"])
    except Exception:
        sys.exit("مقدرتش أقرا مدة الصوت. اتأكد إن ffmpeg متثبت.")


def main():
    force = "--force" in sys.argv
    out = C.path("05_video.mp4")
    audio = C.path("02_voice_clean.mp3")
    if not os.path.exists(audio):
        audio = C.path("02_voice.mp3")
    if not os.path.exists(audio):
        sys.exit("مش لاقي ملف الصوت. شغّل الأول: python step1_audio.py")

    images = []
    for ext in IMG_EXT:
        images += glob.glob(os.path.join(C.ROOT, "04_images", ext))
    images = sorted(images)
    if not images:
        sys.exit("مفيش صور في مجلد 04_images. حط صور بأسماء 01.jpg, 02.jpg, ...")

    if os.path.exists(out) and not force:
        print("الفيديو موجود بالفعل:", out)
        return

    dur = audio_duration(os.path.basename(audio))
    per = dur / len(images)
    print("عدد الصور:", len(images), "— مدة الصوت:", round(dur, 1), "ثانية — كل صورة:", round(per, 1), "ثانية")

    # ملف ترتيب الصور لـ ffmpeg
    lines = []
    for img in images:
        rel = os.path.relpath(img, C.ROOT).replace("\\", "/")
        lines.append("file '" + rel + "'")
        lines.append("duration %.3f" % per)
    rel_last = os.path.relpath(images[-1], C.ROOT).replace("\\", "/")
    lines.append("file '" + rel_last + "'")
    with open(C.path("images.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # مقاس موحد + مسافة من غير تشويه
    vf = ("scale=%d:%d:force_original_aspect_ratio=decrease,"
          "pad=%d:%d:(ow-iw)/2:(oh-ih)/2,setsar=1" % (C.WIDTH, C.HEIGHT, C.WIDTH, C.HEIGHT))

    if C.BURN_SUBTITLES and os.path.exists(C.path("03_subtitles.srt")):
        style = ("FontName=%s,FontSize=%d,PrimaryColour=&H00FFFFFF,"
                 "OutlineColour=&H00000000,Outline=2,Shadow=0,Alignment=2,MarginV=60"
                 % (C.SUBTITLE_FONT, C.SUBTITLE_SIZE))
        vf += ",subtitles=03_subtitles.srt:force_style='" + style + "'"
        print("الترجمة هتتحرق جوه الفيديو.")

    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "images.txt",
           "-i", os.path.basename(audio), "-vf", vf,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-shortest", "05_video.mp4"]
    print(">>", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True, cwd=C.ROOT)
    except FileNotFoundError:
        sys.exit("ffmpeg مش متثبت. شوف README في مجلد Video_Automation")
    except subprocess.CalledProcessError as e:
        sys.exit("ffmpeg فشل (كود " + str(e.returncode) + "). لو المشكلة في الترجمة، جرّب تغيّر الخط في config.py")

    print("تم إنشاء الفيديو:", out)


if __name__ == "__main__":
    main()
