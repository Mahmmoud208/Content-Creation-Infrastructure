"""
الخطوة 4: تقطيع شورتس عمودية 9:16 من الفيديو النهائي.

التشغيل:  python step4_shorts.py
للإعادة:  python step4_shorts.py --force
"""
import os
import subprocess
import sys

import config as C


def main():
    force = "--force" in sys.argv
    video = C.path("05_video.mp4")
    if not os.path.exists(video):
        sys.exit("مش لاقي الفيديو. شغّل الأول: python step3_video.py")

    outdir = C.path("06_shorts")
    os.makedirs(outdir, exist_ok=True)

    if not C.SHORTS:
        print("مفيش شورتس محددة في config.py — عدّل SHORTS الأول.")
        return

    for i, start in enumerate(C.SHORTS, 1):
        name = "short_%02d.mp4" % i
        target = os.path.join(outdir, name)
        if os.path.exists(target) and not force:
            print("الشورت موجود بالفعل:", target)
            continue
        cmd = ["ffmpeg", "-y", "-ss", start, "-t", str(C.SHORT_SECONDS), "-i", "05_video.mp4",
               "-vf", "crop=ih*9/16:ih,scale=%d:%d" % (C.WIDTH, C.HEIGHT),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
               "-c:a", "aac", "-b:a", "160k", "06_shorts/" + name]
        print(">>", " ".join(cmd))
        try:
            subprocess.run(cmd, check=True, cwd=C.ROOT)
        except FileNotFoundError:
            sys.exit("ffmpeg مش متثبت.")
        except subprocess.CalledProcessError as e:
            sys.exit("ffmpeg فشل في الشورت " + str(i) + " (كود " + str(e.returncode) + ")")
        print("تم:", target)


if __name__ == "__main__":
    main()
