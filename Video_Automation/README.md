# Video_Automation — تجميع الفيديو

المرحلة الأخيرة: تحويل الصوت والصور والترجمة لفيديو نهائي، وتقطيع شورتس منه.

## الأدوات

### FFmpeg — الأساس
الرابط: https://github.com/FFmpeg/FFmpeg
الرخصة: LGPL/GPL
التحميل: https://ffmpeg.org/download.html

أهم أداة في المستودع. بتعمل كل حاجة تقريبًا: قص، دمج، حرق ترجمة، ضغط، تغيير صيغة، تحويل لشورتس.

**التأكد إنه متثبت:**
```
ffmpeg -version
```
لو ظهر رقم إصدار يبقى تمام. لو ظهر خطأ، نزّله من الموقع اللي فوق وحطه في `PATH`.

### MoviePy — مونتاج بالكود
الرابط: https://github.com/Zulko/moviepy
الرخصة: MIT

لو عايز تعمل نفس الحاجات ببايثون بدل أوامر طويلة.

```
pip install moviepy
```

### Kdenlive و Shotcut — مونتاج بالماوس
- Kdenlive: https://github.com/KDE/kdenlive (GPL-3.0) — https://kdenlive.org/
- Shotcut: https://github.com/mltframework/shotcut (GPL-3.0) — https://www.shotcut.org/

برامج مونتاج كاملة ومجانية. استخدمها لو عايز تظبيط يدوي: مؤثرات، انتقالات، موسيقى، تصحيح ألوان.

---

## القوالب الجاهزة (مجلد `templates`)

الفكرة: مشروع جديد = نسخة من المجلد ده + تعديل ملف واحد بس (`config.py`).

| الملف | بيعمل إيه |
|---|---|
| `config.py` | الإعدادات: اسم المشروع، الصوت، المقاس، أماكن الشورتس |
| `step1_audio.py` | يحوّل السكريبت لصوت + ينضّفه |
| `step2_subtitles.py` | يطلع ملف الترجمة من الصوت |
| `step3_video.py` | يجمع الصور + الصوت + الترجمة في فيديو |
| `step4_shorts.py` | يقطع الشورتس |
| `run_all.py` | يشغّل الخطوات كلها بالترتيب |

## إزاي تبدأ مشروع جديد

1. انسخ مجلد `templates` كله وسمّيه باسم المشروع، مثلًا `episode_01`.
2. افتح `config.py` وعدّل: اسم المشروع، الصوت اللي عاجبك، مقاس الفيديو.
3. حط السكريبت في ملف `01_script.txt` (سطر لكل جملة).
4. حط الصور في مجلد `04_images` (مرقّمة: `01.jpg`, `02.jpg`, ...).
5. شغّل:

```
python run_all.py
```

أو خطوة خطوة:

```
python step1_audio.py
python step2_subtitles.py
python step3_video.py
python step4_shorts.py
```

## قواعد مهمة في القوالب

- **مفيش إعادة شغل من غير داعي.** لو الملف الناتج موجود، الخطوة بتقوله "موجود" وتكمل. لو عايز تعيد، استخدم `--force`.
- **كل خطوة بتقرا ناتج اللي قبلها.** فلو غيّرت الصوت، شيل `03_subtitles.srt` القديم قبل ما تشغّل الترجمة تاني.
- **مفيش أي أمر بيتمسح أو بيتبعت على الإنترنت.** كل الشغل على جهازك.

## أوامر FFmpeg اللي بتحتاجها كتير

**قص مقطع:**
```
ffmpeg -ss 00:01:30 -t 00:00:30 -i 05_video.mp4 -c copy clip.mp4
```

**حرق الترجمة:**
```
ffmpeg -i 05_video.mp4 -vf "subtitles=03_subtitles.srt:force_style='FontName=Arial,FontSize=24,Outline=2,Alignment=2'" -c:a copy 05_video_subbed.mp4
```

**شورتس عمودي من فيديو أفقي:**
```
ffmpeg -i 05_video.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:v libx264 -crf 23 -c:a aac short.mp4
```

**ضغط الفيديو من غير ما تخسر جودة كتير:**
```
ffmpeg -i 05_video.mp4 -c:v libx264 -crf 26 -preset veryfast -c:a aac -b:a 128k 05_video_small.mp4
```

**صوت من فيديو:**
```
ffmpeg -i 05_video.mp4 -vn -c:a libmp3lame -b:a 192k audio.mp3
```
