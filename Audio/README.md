# Audio — الصوت

المرحلة التانية: من النص لكلام مسموع نضيف، وكمان من الكلام لنص (للترجمة).

## 1. تحويل النص لصوت

### edge-tts (الأسهل والأسرع — ابدأ بيه)
الرابط: https://github.com/rany2/edge-tts
الرخصة: GPL-3.0

بيستخدم أصوات مايكروسوفت المجانية اللي في متصفح Edge. بدون حساب، بدون مفتاح، ونتيجته كويسة في العربي المصري.

**التثبيت:**
```
pip install edge-tts
```

**تشوف الأصوات المتاحة:**
```
edge-tts --list-voices
```
دور على اللي بيبدأ بـ `ar-EG` (مصري) أو `ar-SA` (سعودي).

**تحويل ملف نص لصوت:**
```
edge-tts --file 01_script.txt --voice ar-EG-SalmaNeural --write-media 02_voice.mp3
```

**السرعة:** زوّد `--rate=+10%` لو عايزه أسرع، أو `--rate=-10%` لو أبطأ.

### Piper (أوفلاين على جهازك)
الرابط: https://github.com/OHF-Voice/piper1-gpl
الرخصة: GPL-3.0

بيشتغل من غير إنترنت خالص، سريع جدًا. مناسب لو عايز تشتغل وانترنتك ضعيف.
بينزّل موديلات أصوات منفصلة (فيه أصوات عربية). التفاصيل في صفحة المشروع في قسم Releases.

### Coqui TTS (للمتقدمين)
الرابط: https://github.com/idiap/coqui-ai-TTS
الرخصة: MPL-2.0

أداة قوية لتحويل النص لصوت، وكمان تقدر تدرّب صوت خاص بيك. محتاجة جهاز أقوى وإعدادات أطول، فخليها لوقت لاحق.

---

## 2. تنظيف الصوت

### Audacity (بالماوس)
الرابط: https://github.com/audacity/audacity
الرخصة: GPL-2.0
الموقع الرسمي: https://www.audacityteam.org/

برنامج تحرير صوت كامل. اللي بتحتاجه منه:
1. افتح الملف.
2. اختار الجزء اللي فيه سكوت أو غلط وامسحه.
3. من قائمة `Effect` استخدم `Normalize` عشان تظبط مستوى الصوت.
4. صدّر الملف بـ `File > Export`.

### DeepFilterNet (تنظيف تلقائي)
الرابط: https://github.com/Rikorose/DeepFilterNet
الرخصة: MIT

بيشيل ضوضاء الخلفية (تكييف، شارع، همس) من التسجيل. مفيد لو بتسجل صوتك بنفسك بدل الصوت الآلي.

```
pip install deepfilternet
deepFilter 02_voice.mp3 --output-dir .
```

### FFmpeg (تنظيف بأمر واحد)
لو مش عايز تفتح برنامج، القالب `Video_Automation/templates/step1_audio.py` بيعمل تنظيف تلقائي بأمر ffmpeg (بيقطع الترددات الزايدة وبيظبط مستوى الصوت).

---

## 3. تحويل الكلام لنص (للترجمة)

### Whisper
الرابط: https://github.com/openai/whisper
الرخصة: MIT

```
pip install openai-whisper
whisper 02_voice.mp3 --language Arabic --model small --output_format srt
```

الموديلات من الأصغر للأكبر: `tiny` ثم `base` ثم `small` ثم `medium` ثم `large`.
للعربي: `small` كفاية في أغلب الحالات وبيوفر وقت كبير. لو النتيجة ضعيفة جرّب `medium`.

### faster-whisper (أسرع)
الرابط: https://github.com/SYSTRAN/faster-whisper
الرخصة: MIT

نفس فكرة Whisper بس أسرع وأخف على الذاكرة. لو Whisper بطيء عندك، استخدم ده.

### WhisperX (توقيت دقيق)
الرابط: https://github.com/m-bain/whisperX
الرخصة: BSD-2-Clause

بيطلع توقيت لكل كلمة على حدة، وده بيساعد لو الترجمة بتظهر بدري أو متأخر.

### Subtitle Edit (مراجعة بالماوس)
الرابط: https://github.com/SubtitleEdit/subtitleedit/releases

برنامج ويندوز لمراجعة ملف الترجمة: بيصلّح الإملاء، وبيظبط التوقيت، وبيخليك تشوف الفيديو وأنت بتعدّل.

---

## الترتيب اللي بنمشي بيه

1. `01_script.txt` → edge-tts → `02_voice.mp3`
2. `02_voice.mp3` → ffmpeg أو DeepFilterNet → `02_voice_clean.mp3`
3. `02_voice_clean.mp3` → Whisper → `03_subtitles.srt`
4. لو الترجمة فيها غلط → Subtitle Edit
