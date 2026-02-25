<div align="center">

<br>

# 🦅 Shaheen AI

### Smart Checkout Item Counter · سیستم هوشمند شمارش کالا در صندوق فروشگاه

**Sharp eyes. Every item counted. Nothing slips through.**

**چشم تیزبین. هر کالا شمرده می‌شود. هیچ‌چیز از دست نمی‌رود.**

<br>

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![YOLOv11](https://img.shields.io/badge/YOLO-v11-00FFFF?style=for-the-badge&logo=yolo&logoColor=white)](https://docs.ultralytics.com)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br>

<img src="https://img.shields.io/badge/Status-Production_Ready-brightgreen?style=flat-square" alt="status">
<img src="https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-blue?style=flat-square" alt="platform">

---

**🇬🇧** A computer vision system that counts checkout items using dual hand-tracking & object-tracking with intelligent deduplication — like a falcon that never loses sight of its prey.

**🇮🇷** سیستم بینایی ماشین که با ترکیب ردیابی دست و ردیابی اشیا، کالاهای عبوری از صندوق فروشگاه را می‌شمارد — مثل شاهینی که هیچ طعمه‌ای از چشمش دور نمی‌ماند.

</div>

<br>

---

> [!IMPORTANT]
>
> <div align="center">
>
> ## 💎 Professional Edition · نسخه حرفه‌ای
>
> </div>
>
> **🇬🇧 English:**
> What you see here is a **simplified open-source demo** for enthusiasts and developers who want to explore AI-powered checkout counting. The **Shaheen Professional Edition** is a fully custom-built, enterprise-grade system featuring **7 layers of combined AI** engineered for maximum accuracy. This demo is the trailer — the Pro Edition is the full movie.
>
> **🇮🇷 فارسی:**
> آنچه در این ریپازیتوری می‌بینید یک **نسخه دمو ساده‌شده** برای علاقه‌مندان و توسعه‌دهندگان است. **نسخه حرفه‌ای شاهین** به صورت **کاملاً اختصاصی** از صفر طراحی شده و با **۷ لایه هوش مصنوعی** ترکیبی، دقت شمارش را به حداکثر می‌رساند. این دمو تریلر فیلم است — نسخه حرفه‌ای، خود فیلم کامل.
>
> <br>
>
> |  | 🟢 Demo · دمو | 🔷 Professional · حرفه‌ای |
> |---|:---:|:---:|
> | AI Layers · لایه‌های هوش مصنوعی | 2 | **7** |
> | Tracking · موتور ردیابی | ByteTrack | **BoTSORT + Re-ID** |
> | Zone System · سیستم نواحی | Single line · خط تکی | **3-Zone Validation · ۳ ناحیه** |
> | Segmentation · سگمنتیشن | — | ✅ Pixel-level · جداسازی پیکسلی |
> | Speed Estimation · تخمین سرعت | — | ✅ Suspicious pass detection · تشخیص عبور مشکوک |
> | VisionEye · دیده‌بان ناظر | — | ✅ Line-of-sight analysis · تحلیل خط دید |
> | Analytics · داشبورد | — | ✅ Real-time charts · نمودار لحظه‌ای |
> | POS Integration · اتصال صندوق | Mock · شبیه‌سازی | ✅ WebSocket / Serial / HTTP |
> | Email Alerts · هشدار ایمیلی | — | ✅ Auto mismatch alerts · اعلان خودکار |
> | Clip Recording · ضبط کلیپ | — | ✅ 5s auto clips · ویدیو ۵ ثانیه‌ای |
> | Setup Wizard · تنظیم | 2-click · ۲ کلیک | ✅ **7-step visual · ۷ مرحله بصری** |
> | Anti-Theft · ضد سرقت | Basic · پایه | ✅ Multi-layer · اعتبارسنجی چند لایه |
>
> <br>
>
> 📩 **Interested? Reach out for a private demo and licensing:**
>
> 📩 **علاقه‌مندید؟ برای دموی خصوصی و لایسنس تماس بگیرید:**
>
> [![Email](https://img.shields.io/badge/Email-imanbahmani@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:imanbahmani@gmail.com)
> [![GitHub](https://img.shields.io/badge/GitHub-imanbahmani-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/imanbahmani)

<br>

---

## 🎯 Overview · معرفی

<table>
<tr>
<td width="50%">

### 🇬🇧 English

Shaheen uses a **dual-system architecture** for maximum item counting accuracy:

- **System 1 — Hand Tracker:** Detects cashier's hand crossing the counting line
- **System 2 — Object Tracker:** ByteTrack-powered object tracking across the line
- **Smart Merge:** Deduplication when both systems fire simultaneously

</td>
<td width="50%">

### 🇮🇷 فارسی

شاهین از **معماری دوگانه** برای رسیدن به حداکثر دقت شمارش استفاده می‌کند:

- **سیستم ۱ — ردیابی دست:** تشخیص عبور دست صندوق‌دار از خط شمارش
- **سیستم ۲ — ردیابی شیء:** ردیابی اشیا با ByteTrack هنگام عبور از خط
- **ادغام هوشمند:** حذف شمارش تکراری وقتی هر دو سیستم همزمان فعال شوند

</td>
</tr>
</table>

<br>

## ✨ Features · امکانات

| Feature · امکان | Description · توضیح |
|---|---|
| 🖐️ **Dual Pipeline · خط لوله دوگانه** | Hand + Object crossing detection · ترکیب ردیابی دست + شیء |
| 🔗 **Smart Merge · ادغام هوشمند** | Intelligent deduplication · حذف شمارش تکراری |
| 📦 **ByteTrack** | State-of-the-art multi-object tracking · ردیابی چند شیء پیشرفته |
| 🎯 **Interactive Setup · تنظیم تعاملی** | Click-to-set counting line · تنظیم خط شمارش با کلیک |
| 🧾 **Live Receipt · فاکتور زنده** | Real-time item overlay · نمایش لحظه‌ای لیست کالا |
| 💡 **Flash Effects · افکت بصری** | Animated counting indicators · انیمیشن شمارش |
| 🔄 **Live Reset · ریست لحظه‌ای** | Reset counters mid-session · صفر کردن شمارنده |
| 🎬 **Video Output · خروجی ویدیو** | Record with all overlays · ذخیره با تمام افکت‌ها |
| 🌐 **Persian UI · رابط فارسی** | Full RTL with Vazirmatn font · پشتیبانی کامل فارسی |
| ⚡ **Adaptive FPS · پردازش تطبیقی** | Auto frame-skip for ~20fps · تنظیم خودکار نرخ فریم |

<br>

## 🏗️ Architecture · معماری

```
┌─────────────────────────────────────────────────────────────┐
│              Video Input · ورودی ویدیو (Camera / File)       │
│                              │                               │
│                      ┌───────▼───────┐                       │
│                      │  YOLO Model   │                       │
│                      │   مدل YOLO    │                       │
│                      └───┬───────┬───┘                       │
│                          │       │                           │
│              ┌───────────▼─┐   ┌─▼───────────┐              │
│              │  System 1   │   │  System 2    │              │
│              │  Hand Track  │   │  ByteTrack   │              │
│              │  سیستم ۱    │   │  سیستم ۲     │              │
│              └──────┬──────┘   └──────┬───────┘              │
│                     │                 │                       │
│                     └────────┬────────┘                       │
│                      ┌───────▼───────┐                       │
│                      │  Smart Merge   │                       │
│                      │  ادغام هوشمند  │                       │
│                      └───────┬───────┘                       │
│                              │                               │
│                      ┌───────▼───────┐                       │
│                      │ Receipt + UI   │                       │
│                      │  فاکتور + UI  │                       │
│                      └───────────────┘                       │
└─────────────────────────────────────────────────────────────┘
```

<br>

## 📋 Requirements · پیش‌نیازها

- **Python** 3.9+ · نسخه ۳.۹ به بالا
- **YOLO model weights** · فایل وزن مدل (e.g., `yolo26n.pt`)
- **Webcam or video file** · وبکم یا فایل ویدیو
- *(Optional)* Vazirmatn font for Persian UI · فونت وزیرمتن (اختیاری)

<br>

## 🚀 Installation · نصب

### Conda (Recommended · پیشنهادی)

```bash
# Clone · کلون ریپازیتوری
git clone https://github.com/imanbahmani/shaheen-ai.git
cd shaheen-ai

# Create environment · ساخت محیط
conda create -n shaheen python=3.11 -y
conda activate shaheen

# Install dependencies · نصب وابستگی‌ها
pip install -r requirements.txt
pip install Pillow arabic-reshaper python-bidi supervision
```

### pip + venv

```bash
git clone https://github.com/imanbahmani/shaheen-ai.git
cd shaheen-ai

python -m venv venv

# Windows · ویندوز
venv\Scripts\activate

# macOS / Linux · مک / لینوکس
source venv/bin/activate

pip install -r requirements.txt
pip install Pillow arabic-reshaper python-bidi supervision
```

### Download Fonts · دانلود فونت (Optional · اختیاری)

```bash
curl -L -o Vazirmatn-Bold.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Bold.ttf
curl -L -o Vazirmatn-Regular.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Regular.ttf
```

<br>

## ⚡ Quick Start · شروع سریع

```bash
# 1. Interactive setup — click to draw counting line
# ۱. تنظیم تعاملی — خط شمارش را با کلیک بکشید
python main.py --source 0 --configure

# 2. Run with webcam · اجرا با وبکم
python main.py --source 0

# 3. Run with video file · اجرا با فایل ویدیو
python main.py --source checkout_video.mp4

# 4. Save output video · ذخیره خروجی ویدیو
python main.py --source 0 --output result.mp4
```

<br>

## 🎮 Usage · استفاده

### Command Line Arguments · آرگومان‌های خط فرمان

| Arg · آرگومان | Default · پیش‌فرض | Description · توضیح |
|---|---|---|
| `--source` | `0` | Video source · منبع ویدیو (webcam index or file path) |
| `--output` | `None` | Save processed video · ذخیره ویدیوی پردازش‌شده |
| `--model` | from config | YOLO model path · مسیر مدل |
| `--config` | `config.json` | Config file path · مسیر فایل تنظیمات |
| `--configure` | `False` | Launch interactive setup · اجرای تنظیم تعاملی |
| `--direction` | from config | Counting direction · جهت شمارش: `up` / `down` |

### Keyboard Controls · کلیدهای میانبر

| Key · کلید | Action · عملکرد |
|---|---|
| `R` | Reset all counters · ریست شمارنده‌ها |
| `Q` | Quit · خروج |

### Interactive Configuration · تنظیم تعاملی (`--configure`)

<table>
<tr>
<td width="50%">

**🇬🇧** Launch with `--configure` to see the first frame. **Click two points** to define the counting line. Settings saved to `config.json`. Press **ESC** to skip.

</td>
<td width="50%">

**🇮🇷** با اجرای `--configure` اولین فریم نمایش داده می‌شود. با **کلیک دو نقطه** خط شمارش را مشخص کنید. تنظیمات در `config.json` ذخیره می‌شود. با **ESC** رد کنید.

</td>
</tr>
</table>

<br>

## ⚙️ Configuration · تنظیمات

```json
{
  "model_path": "yolo26n.pt",
  "confidence": 0.08,
  "counting_line": [[36, 814], [1066, 815]],
  "count_direction": "down",
  "hand_cooldown": 8,
  "obj_cooldown": 10,
  "line_thickness": 50,
  "merge_window": 12
}
```

| Parameter · پارامتر | Description · توضیح |
|---|---|
| `model_path` | YOLO weights path · مسیر فایل وزن مدل |
| `confidence` | Detection threshold (lower = more sensitive) · آستانه تشخیص |
| `counting_line` | Two `[x, y]` points · دو نقطه خط شمارش |
| `count_direction` | `up` / `down` · جهت شمارش |
| `hand_cooldown` | Min frames between hand crossings · حداقل فریم بین عبور دست |
| `obj_cooldown` | Min frames between object crossings · حداقل فریم بین عبور شیء |
| `line_thickness` | Detection zone width · عرض ناحیه تشخیص |
| `merge_window` | Dedup frame window · پنجره ادغام دست + شیء |

<br>

## 🧠 How It Works · نحوه عملکرد

<table>
<tr>
<td width="50%">

### 🇬🇧 English

**System 1 — Hand Tracking:**
The largest `person` (class 0) bounding box serves as the "hand" proxy. When its center crosses the counting line, a hand-crossing event fires.

**System 2 — Object Tracking:**
All non-person detections go to ByteTrack for persistent ID assignment. When a tracked object crosses the line without overlapping the hand, it's counted.

**Smart Merge:**
If hand + object crossings occur within `merge_window` frames, only **one** item is counted — eliminating double-counting.

</td>
<td width="50%">

### 🇮🇷 فارسی

**سیستم ۱ — ردیابی دست:**
بزرگترین باکس `person` (کلاس ۰) به عنوان «دست» استفاده می‌شود. وقتی مرکز آن از خط شمارش عبور کند، رویداد ثبت می‌شود.

**سیستم ۲ — ردیابی شیء:**
تمام تشخیص‌های غیر person به ByteTrack داده می‌شوند. وقتی مرکز شیء از خط عبور کند و با دست همپوشانی نداشته باشد، شمرده می‌شود.

**ادغام هوشمند:**
اگر عبور دست و شیء در بازه `merge_window` فریم باشد، فقط **یک** آیتم شمرده می‌شود — بدون شمارش تکراری.

</td>
</tr>
</table>

<br>

## 📁 Project Structure · ساختار پروژه

```
shaheen-ai/
├── main.py              # Main application · برنامه اصلی
├── config.json          # Configuration · تنظیمات
├── requirements.txt     # Dependencies · وابستگی‌ها
├── README.md            # This file · همین فایل
├── .gitignore           # Git ignore rules · قوانین گیت
├── Vazirmatn-Bold.ttf   # Persian font · فونت فارسی (download separately)
├── Vazirmatn-Regular.ttf
├── checkout_counter.log # Runtime log · لاگ اجرا (generated)
└── mismatch_clips/      # Incident clips · کلیپ‌های مغایرت (generated)
```

<br>

## 🤖 Model Selection · انتخاب مدل

| Model · مدل | Type · نوع | Speed · سرعت | Accuracy · دقت | Note · توصیه |
|---|---|---|---|---|
| `yolo26n.pt` | Detection | ⚡⚡⚡ | ★★★☆☆ | Low-end GPU / CPU · سخت‌افزار ضعیف |
| `yolo26s.pt` | Detection | ⚡⚡ | ★★★★☆ | Balanced · تعادل |
| `yolo26n-seg.pt` | Segmentation | ⚡⚡ | ★★★★☆ | **Recommended ✅ · پیشنهادی** |
| `yolo26s-seg.pt` | Segmentation | ⚡ | ★★★★★ | Max accuracy · بالاترین دقت |

> **🇬🇧 Why Segmentation?** When items are adjacent, detection gives one large box. Segmentation separates each item at pixel level.
>
> **🇮🇷 چرا Segmentation؟** وقتی دو کالا کنار هم باشند، Detection یک باکس بزرگ می‌دهد. اما Segmentation مرز دقیق هر کالا را پیکسلی جدا می‌کند.

<br>

## 📊 Outputs · خروجی‌ها

| Output · خروجی | Description · توضیح |
|---|---|
| `checkout_counter.log` | Timestamped event log · لاگ رویدادها با تایم‌استمپ |
| `mismatch_clips/` | 5-second incident clips · ویدیوهای ۵ ثانیه‌ای مغایرت |
| `config.json` | Persisted config · تنظیمات ذخیره‌شده |
| Video window · پنجره ویدیو | Live view with receipt overlay · نمای زنده با فاکتور |

<br>

## 🔌 POS Integration · اتصال به صندوق فروشگاه

<table>
<tr>
<td width="50%">

**🇬🇧** Replace `MockPOS` with your actual POS connection:

</td>
<td width="50%">

**🇮🇷** کلاس `MockPOS` را با اتصال واقعی جایگزین کنید:

</td>
</tr>
</table>

```python
# WebSocket
import websocket
ws = websocket.WebSocketApp("ws://pos-server:8080/scans",
    on_message=lambda ws, msg: pos.scan())

# Serial Barcode Scanner · بارکدخوان سریال
import serial
ser = serial.Serial('COM3', 9600)  # Windows
while True:
    if ser.readline():
        pos.scan()

# HTTP Webhook
from flask import Flask
app = Flask(__name__)

@app.route('/scan', methods=['POST'])
def scan():
    pos.scan()
    return 'ok'
```

<br>

## 📝 License · لایسنس

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

این پروژه تحت لایسنس MIT منتشر شده است.

<br>

## 👤 Author · سازنده

<div align="center">

**Iman Bahmani · ایمان بهمنی**

[![GitHub](https://img.shields.io/badge/GitHub-imanbahmani-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/imanbahmani)
[![Email](https://img.shields.io/badge/Email-imanbahmani@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:imanbahmani@gmail.com)

</div>

<br>

---

<div align="center">

Made with ❤️ and Computer Vision · ساخته شده با ❤️ و بینایی ماشین

*If you found this useful, give it a ⭐ · اگه مفید بود، یه ستاره بزنید*

</div>
# shaheen-ai
