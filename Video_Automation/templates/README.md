# القوالب

كل الملفات دي بتشتغل مع بعض. متغيّرش غير `config.py`.

## الترتيب

```
01_script.txt  --(step1_audio.py)-->  02_voice.mp3  -->  02_voice_clean.mp3
02_voice_clean.mp3 --(step2_subtitles.py)-->  03_subtitles.srt
04_images/ + 02_voice_clean.mp3 + 03_subtitles.srt --(step3_video.py)-->  05_video.mp4
05_video.mp4 --(step4_shorts.py)-->  06_shorts/short_01.mp4 ...
```

## قبل ما تبدأ

1. بايثون متثبت على الجهاز (نسخة 3.9 أو أحدث): اكتب `python --version` في Terminal.
2. الأدوات: `pip install -r requirements.txt` (من جذر المستودع).
3. FFmpeg متثبت: اكتب `ffmpeg -version`.

## التشغيل

```
python run_all.py
```

أو خطوة خطوة، وكل خطوة بتطبع بالعربي هي بتعمل إيه.

## لو حصل خطأ

- **"مش لاقي ملف السكريبت"**: الملف لازم يكون اسمه `01_script.txt` جوه مجلد المشروع.
- **"مفيش صور"**: حط صور في `04_images` بأسماء `01.jpg`, `02.jpg`, ...
- **`ffmpeg` مش معروف**: متثبتش أو مش في `PATH`.
- **مربعات في الترجمة**: غيّر `SUBTITLE_FONT` في `config.py`.
