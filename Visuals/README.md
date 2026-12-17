# Visuals — الصور

المرحلة التالتة: صور الفيديو. إما تولدها بالذكاء الاصطناعي، أو تجهز صور موجودة.

## 1. توليد الصور

### ComfyUI (الأقوى، والأنضف في التحديثات)
الرابط: https://github.com/Comfy-Org/ComfyUI
الرخصة: GPL-3.0

أداة توليد صور على جهازك بواجهة عُقد (بتوصل مربعات ببعض). أقوى أداة مجانية، وبتتحدث باستمرار.
**محتاج كارت شاشة NVIDIA بـ 8 جيجا أو أكثر** (4 جيجا بيشتغل بصعوبة وبموديلات صغيرة).

فيه نسخة محمولة لويندوز في صفحة Releases، مش محتاجة تثبيت بايثون.

### Stable Diffusion WebUI (واجهة أبسط)
الرابط: https://github.com/AUTOMATIC1111/stable-diffusion-webui
الرخصة: AGPL-3.0

واجهة ويب بسيطة: تكتب الوصف وتدوس Generate. أسهل في البداية من ComfyUI، بس أبطأ في التحديث.

**التثبيت على ويندوز:** نزّل المشروع، وبعدين دوس دبل كليك على `webui-user.bat`. أول مرة بينزّل حاجات كتير، فسيبها تخلص.

---

## 2. معالجة الصور بعد التوليد

### rembg — إزالة الخلفية
الرابط: https://github.com/danielgatis/rembg
الرخصة: MIT

```
pip install rembg
rembg i 04_images/01.jpg 04_images/01_no_bg.png
```

### Pillow — معالجة بالكود
الرابط: https://github.com/python-pillow/Pillow
الرخصة: MIT-CMU

أساس أي معالجة صور ببايثون: قص، تغيير مقاس، كتابة نص على الصورة، تحويل الصيغ.

```
pip install Pillow
```

```python
from PIL import Image
img = Image.open("04_images/01.jpg")
img = img.resize((1080, 1920))
img.save("04_images/01_ready.jpg", quality=90)
```

### ImageMagick — بأمر واحد
الرابط: https://github.com/ImageMagick/ImageMagick
الرخصة: ImageMagick License (مفتوحة المصدر)
الموقع الرسمي: https://imagemagick.org/

```
magick 04_images/01.jpg -resize 1080x1920^ -gravity center -extent 1080x1920 04_images/01_ready.jpg
```

ده بيخلي أي صورة بمقاس الفيديو بالظبط من غير ما تتمط.

---

## نصايح للصور اللي هتتقطع في فيديو

- خلي كل الصور بنفس المقاس، وبنفس الأسلوب (كرتون، واقعي، رسم).
- لو عايز نفس الشخصية في كل الصور، استخدم نفس الوصف بالظبط في كل صورة (فيه قالب جاهز في `templates/image_prompt_template.md`).
- مقاس الشورتس/الريلز: 1080×1920. الفيديو العادي: 1920×1080.
- خلي مسافة فاضية تحت الصورة عشان الترجمة متغطيش وش الشخصية.
