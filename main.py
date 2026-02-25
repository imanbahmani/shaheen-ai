"""
🦅 Shaheen AI — Smart Checkout Item Counter
=============================================
Author: Iman Bahmani (imanbahmani@gmail.com)
GitHub: https://github.com/imanbahmani/shaheen-ai
License: MIT

Sharp eyes. Every item counted. Nothing slips through.

Dual-system architecture:
  System 1: Hand crossing detection → +1
  System 2: Object tracking (ByteTrack) crossing → +1

Smart Merge:
  - Hand + Object cross simultaneously → counted once
  - Only hand crosses → counted
  - Only object crosses → counted
  = Maximum accuracy

Installation:
    conda create -n shaheen python=3.11 -y
    conda activate shaheen
    pip install -r requirements.txt

Font (optional, for Persian UI):
    curl -L -o Vazirmatn-Bold.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Bold.ttf
    curl -L -o Vazirmatn-Regular.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Regular.ttf

Usage:
    python main.py --source 0 --configure    # Interactive setup
    python main.py --source video.mp4        # Run with video
    python main.py --source 0               # Run with webcam
"""

import argparse
import json
import logging
import os
import random
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
from ultralytics import YOLO

try:
    import supervision as sv
    HAS_SV = True
except ImportError:
    HAS_SV = False
    print("⚠️  pip install supervision")

try:
    from PIL import Image, ImageDraw, ImageFont
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("checkout_counter.log", encoding="utf-8"),
    ],
)
log = logging.getLogger("checkout")


# ═══════════════════════════════════════════════════════════════════════════
#  فونت فارسی
# ═══════════════════════════════════════════════════════════════════════════
SCRIPT_DIR = Path(__file__).parent
FONT_SEARCH = [
    str(SCRIPT_DIR / "Vazirmatn-Bold.ttf"),
    str(SCRIPT_DIR / "Vazirmatn-Regular.ttf"),
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
    "C:/Windows/Fonts/tahoma.ttf",
]
_fc = {}


def _font(size):
    if size in _fc:
        return _fc[size]
    for fp in FONT_SEARCH:
        if os.path.exists(fp):
            try:
                f = ImageFont.truetype(fp, size)
                _fc[size] = f
                return f
            except Exception:
                continue
    f = ImageFont.load_default()
    _fc[size] = f
    return f


def put(frame, text, x, y, size=28, color=(255, 255, 255), anchor="lt"):
    """Draw text. anchor: lt/rt/ct"""
    if not HAS_PIL:
        cv2.putText(frame, text, (x, y + size),
                    cv2.FONT_HERSHEY_SIMPLEX, size / 35, color, 2)
        return frame
    fnt = _font(size)
    pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    if anchor == "rt":
        x -= tw
    elif anchor == "ct":
        x -= tw // 2
    draw.text((x + 1, y + 1), text, font=fnt, fill=(0, 0, 0))
    draw.text((x, y), text, font=fnt, fill=color)
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


def glass(frame, x, y, w, h, op=0.85):
    ov = frame.copy()
    cv2.rectangle(ov, (x, y), (x + w, y + h), (18, 20, 32), -1)
    cv2.addWeighted(ov, op, frame, 1 - op, 0, frame)
    cv2.rectangle(frame, (x, y), (x + w, y + h), (180, 120, 40), 2)
    cv2.line(frame, (x + 1, y + 1), (x + w - 1, y + 1), (200, 150, 60), 1)
    return frame


# ═══════════════════════════════════════════════════════════════════════════
#  تنظیمات
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class Config:
    model_path: str = "yolo26n.pt"
    confidence: float = 0.08            # very low → catch everything
    counting_line: list = field(default_factory=lambda: [[20, 400], [1260, 400]])
    count_direction: str = "down"
    hand_cooldown: int = 8              # frames between hand crossings
    obj_cooldown: int = 10              # frames between same-object crossings
    line_thickness: int = 50            # detection zone width
    merge_window: int = 12             # frames: hand+obj crossing within this = 1 item

    def save(self, path="config.json"):
        with open(path, "w") as f:
            json.dump(self.__dict__, f, indent=2)

    @classmethod
    def load(cls, path="config.json"):
        if os.path.exists(path):
            with open(path) as f:
                data = json.load(f)
            c = cls()
            for k, v in data.items():
                if hasattr(c, k):
                    setattr(c, k, v)
            return c
        return cls()


# ═══════════════════════════════════════════════════════════════════════════
#  تنظیم خط
# ═══════════════════════════════════════════════════════════════════════════
class Configurator:
    def __init__(self, frame):
        self.frame = frame.copy()
        self.display = frame.copy()
        self.points = []
        self.done = False

    def _cb(self, event, x, y, flags, param):
        if event != cv2.EVENT_LBUTTONDOWN or self.done:
            return
        self.points.append([x, y])
        self._draw()
        if len(self.points) == 2:
            self.done = True

    def _draw(self):
        self.display = self.frame.copy()
        h, w = self.display.shape[:2]
        for p in self.points:
            cv2.circle(self.display, tuple(p), 8, (0, 255, 255), -1)
        if len(self.points) == 2:
            cv2.line(self.display, tuple(self.points[0]),
                     tuple(self.points[1]), (0, 255, 255), 3)
        cv2.rectangle(self.display, (0, 0), (w, 50), (0, 0, 0), -1)
        msgs = ["Click FIRST point...", "Click SECOND point...", "Starting..."]
        cv2.putText(self.display, msgs[min(len(self.points), 2)],
                    (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    def run(self):
        win = "Draw Counting Line"
        cv2.namedWindow(win, cv2.WINDOW_NORMAL)
        cv2.setMouseCallback(win, self._cb)
        self._draw()
        while not self.done:
            cv2.imshow(win, self.display)
            if (cv2.waitKey(1) & 0xFF) == 27:
                self.points = []
                break
        if self.done:
            cv2.imshow(win, self.display)
            cv2.waitKey(500)
        cv2.destroyWindow(win)
        return self.points if len(self.points) == 2 else None


# ═══════════════════════════════════════════════════════════════════════════
#  فلش
# ═══════════════════════════════════════════════════════════════════════════
class Flash:
    def __init__(self):
        self.events = []

    def add(self, x, y, num, source="hand"):
        color = (0, 255, 80) if source == "hand" else (255, 200, 50)
        self.events.append({
            't': time.time(), 'x': int(x), 'y': int(y),
            'n': num, 'color': color, 'src': source
        })

    def draw(self, frame):
        now = time.time()
        alive = []
        for e in self.events:
            dt = now - e['t']
            if dt > 2.5:
                continue
            alive.append(e)
            a = max(0, 1.0 - dt / 2.5)
            r = int(35 + dt * 50)
            ov = frame.copy()
            cv2.circle(ov, (e['x'], e['y']), r, e['color'], 4)
            cv2.addWeighted(ov, a * 0.7, frame, 1 - a * 0.7, 0, frame)
            if dt < 1.5:
                ov2 = frame.copy()
                cv2.circle(ov2, (e['x'], e['y']), 26, e['color'], -1)
                cv2.addWeighted(ov2, a * 0.9, frame, 1 - a * 0.9, 0, frame)
                cv2.putText(frame, str(e['n']),
                            (e['x'] - 10, e['y'] + 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
                # Source indicator
                label = "H" if e['src'] == "hand" else "O"
                cv2.putText(frame, label,
                            (e['x'] - 5, e['y'] - r - 8),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, e['color'], 2)
        self.events = alive
        return frame


# ═══════════════════════════════════════════════════════════════════════════
#  هندسه
# ═══════════════════════════════════════════════════════════════════════════
def signed_dist(cx, cy, lx1, ly1, lx2, ly2):
    """Signed distance from point to line."""
    dx, dy = lx2 - lx1, ly2 - ly1
    length = max(1, (dx * dx + dy * dy) ** 0.5)
    return (dx * (cy - ly1) - dy * (cx - lx1)) / length


def box_center(b):
    return (int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2))


def box_area(b):
    return max(0, (b[2] - b[0]) * (b[3] - b[1]))


def boxes_overlap(a, b):
    """IoU-like overlap ratio of a inside b."""
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0, ix2 - ix1) * max(0, iy2 - iy1)
    return inter / max(1, box_area(a))


# ═══════════════════════════════════════════════════════════════════════════
#  صندوق اصلی
# ═══════════════════════════════════════════════════════════════════════════
class CheckoutCounter:
    def __init__(self, source, cfg, output=None):
        self.cfg = cfg
        self.source = source
        self.output = output
        self.model = YOLO(cfg.model_path)

        # Object tracker
        self.tracker = None
        if HAS_SV:
            self.tracker = sv.ByteTrack(
                track_activation_threshold=0.05,
                lost_track_buffer=60,
                minimum_matching_threshold=0.5,
                frame_rate=20,
            )

        self.lp1 = cfg.counting_line[0]
        self.lp2 = cfg.counting_line[1]

        # ── سیستم ۱: دست ──
        self.hand_prev_side = None
        self.hand_cooldown = 0
        self.hand_max_pos = 0
        self.hand_max_neg = 0
        self.hand_last_d = 0
        self.hand_cross_count = 0

        # ── سیستم ۲: اشیا ──
        self.obj_sides = {}         # tracker_id → last side
        self.obj_cooldowns = {}     # tracker_id → cooldown
        self.obj_cross_count = 0

        # ── ادغام ──
        self.item_count = 0
        self.receipt = []           # (name, price)
        self.total = 0
        self.flash = Flash()

        # Dedup: recent crossing timestamps
        self.last_hand_cross_frame = -999
        self.last_obj_cross_frame = -999

    def run(self):
        cap = cv2.VideoCapture(self.source)
        if not cap.isOpened():
            log.error(f"Cannot open: {self.source}")
            sys.exit(1)

        W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        FPS = int(cap.get(cv2.CAP_PROP_FPS)) or 25

        # Frame skip for ~20fps effective
        target_fps = 20
        skip = max(1, round(FPS / target_fps))
        eff_fps = FPS // skip

        writer = None
        if self.output:
            writer = cv2.VideoWriter(
                self.output, cv2.VideoWriter_fourcc(*"mp4v"), eff_fps, (W, H))

        log.info(f"▶️  صندوق فروشگاه | {W}x{H}@{FPS}fps → {eff_fps}fps مؤثر")
        log.info(f"   🖐️ سیستم ۱: عبور دست از خط")
        log.info(f"   📦 سیستم ۲: عبور شیء از خط (ByteTrack)")
        log.info(f"   🔗 ادغام هوشمند: حذف تکرار")

        lx1, ly1 = self.lp1
        lx2, ly2 = self.lp2
        half_t = self.cfg.line_thickness / 2
        frame_num = 0
        proc_frame = 0

        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                frame_num += 1
                if frame_num % skip != 0:
                    continue
                proc_frame += 1

                display = frame.copy()

                # ══════════════════════════════════════════
                # YOLO: detect ALL
                # ══════════════════════════════════════════
                results = self.model(
                    frame, conf=self.cfg.confidence, verbose=False
                )[0]

                hand_box = None
                hand_cx, hand_cy = None, None
                obj_boxes = []
                obj_confs = []
                obj_cls = []

                if results.boxes is not None and len(results.boxes) > 0:
                    boxes = results.boxes.xyxy.cpu().numpy()
                    classes = results.boxes.cls.cpu().numpy().astype(int)
                    confs = results.boxes.conf.cpu().numpy()

                    # Best person = hand
                    pmask = classes == 0
                    if pmask.any():
                        pboxes = boxes[pmask]
                        areas = np.array([box_area(b) for b in pboxes])
                        best = np.argmax(areas)
                        hand_box = pboxes[best]
                        hand_cx, hand_cy = box_center(hand_box)

                    # Non-person objects
                    for i in range(len(boxes)):
                        if classes[i] == 0:
                            continue
                        obj_boxes.append(boxes[i])
                        obj_confs.append(confs[i])
                        obj_cls.append(classes[i])

                # ══════════════════════════════════════════
                # سیستم ۲: ByteTrack — ترک اشیا
                # ══════════════════════════════════════════
                tracked = None
                obj_crossed_this_frame = False

                if HAS_SV and self.tracker and obj_boxes:
                    det = sv.Detections(
                        xyxy=np.array(obj_boxes, dtype=np.float32),
                        confidence=np.array(obj_confs, dtype=np.float32),
                        class_id=np.array(obj_cls, dtype=int),
                    )
                    tracked = self.tracker.update_with_detections(det)

                    if tracked.tracker_id is not None:
                        for i, tid in enumerate(tracked.tracker_id):
                            cx, cy = box_center(tracked.xyxy[i])
                            d = signed_dist(cx, cy, lx1, ly1, lx2, ly2)
                            side = 1 if d > 0 else -1

                            # Update cooldown
                            if tid in self.obj_cooldowns:
                                self.obj_cooldowns[tid] = max(
                                    0, self.obj_cooldowns[tid] - 1)

                            if tid in self.obj_sides:
                                prev = self.obj_sides[tid]
                                cd = self.obj_cooldowns.get(tid, 0)

                                if (side != prev and abs(d) > 10 and cd == 0):
                                    direction = "down" if side > 0 else "up"
                                    if direction == self.cfg.count_direction:
                                        # Object crossed!
                                        # Check if overlapping with hand (= same event)
                                        is_hand_held = False
                                        if hand_box is not None:
                                            ov = boxes_overlap(
                                                tracked.xyxy[i], hand_box)
                                            if ov > 0.15:
                                                is_hand_held = True

                                        if not is_hand_held:
                                            # Independent object crossing!
                                            self.obj_cross_count += 1
                                            obj_crossed_this_frame = True
                                            self.obj_cooldowns[tid] = self.cfg.obj_cooldown
                                            self.last_obj_cross_frame = proc_frame

                                            # Only count if NOT near a hand crossing
                                            near_hand = abs(
                                                proc_frame - self.last_hand_cross_frame
                                            ) <= self.cfg.merge_window

                                            if not near_hand:
                                                self._add_item(cx, cy, "obj")
                                                log.info(
                                                    f"   📦 شیء #{tid} مستقل "
                                                    f"از خط رد شد → "
                                                    f"محصول #{self.item_count}"
                                                )
                                            else:
                                                log.info(
                                                    f"   📦 شیء #{tid} همزمان "
                                                    f"با دست (ادغام شد)"
                                                )
                                        else:
                                            self.obj_cooldowns[tid] = self.cfg.obj_cooldown

                            self.obj_sides[tid] = side

                # ══════════════════════════════════════════
                # سیستم ۱: عبور دست
                # ══════════════════════════════════════════
                hand_crossed = False
                if self.hand_cooldown > 0:
                    self.hand_cooldown -= 1

                if hand_cx is not None:
                    d = signed_dist(hand_cx, hand_cy, lx1, ly1, lx2, ly2)

                    if d > 0:
                        self.hand_max_pos = max(self.hand_max_pos, d)
                    else:
                        self.hand_max_neg = min(self.hand_max_neg, d)

                    current_side = 1 if d > 0 else -1
                    prev_side = 1 if self.hand_last_d > 0 else -1

                    # Detect crossing
                    sign_changed = (current_side != prev_side and abs(d) > 5)
                    far_enough = (self.hand_max_pos > half_t * 0.4 and
                                  abs(self.hand_max_neg) > half_t * 0.4)

                    crossed = False
                    if sign_changed and self.hand_cooldown == 0:
                        crossed = True
                    elif (far_enough and
                          self.hand_prev_side is not None and
                          current_side != self.hand_prev_side and
                          abs(d) > half_t * 0.3 and
                          self.hand_cooldown == 0):
                        crossed = True

                    if crossed:
                        direction = "down" if current_side > 0 else "up"
                        if direction == self.cfg.count_direction:
                            self.hand_cross_count += 1
                            hand_crossed = True
                            self.hand_cooldown = self.cfg.hand_cooldown
                            self.last_hand_cross_frame = proc_frame

                            # Check if an obj already counted this
                            near_obj = abs(
                                proc_frame - self.last_obj_cross_frame
                            ) <= self.cfg.merge_window

                            if not near_obj:
                                self._add_item(hand_cx, hand_cy, "hand")
                                log.info(
                                    f"🖐️ دست از خط رد شد → "
                                    f"محصول #{self.item_count}"
                                )
                            else:
                                log.info(
                                    f"🖐️ دست رد شد (شیء قبلاً شمرده)"
                                )
                        else:
                            self.hand_cooldown = self.cfg.hand_cooldown

                        self.hand_max_pos = 0
                        self.hand_max_neg = 0

                    if current_side != 0:
                        self.hand_prev_side = current_side
                    self.hand_last_d = d

                # ══════════════════════════════════════════
                # رسم
                # ══════════════════════════════════════════

                # ── ناحیه شمارش ──
                ht = self.cfg.line_thickness // 2
                zone_pts = np.array([
                    [lx1, ly1 - ht], [lx2, ly2 - ht],
                    [lx2, ly2 + ht], [lx1, ly1 + ht]
                ], dtype=np.int32)
                zone_ov = display.copy()
                cv2.fillPoly(zone_ov, [zone_pts], (0, 180, 255))
                cv2.addWeighted(zone_ov, 0.15, display, 0.85, 0, display)
                cv2.line(display, tuple(self.lp1), tuple(self.lp2),
                         (0, 255, 255), 2)

                # ── دست (نارنجی / سبز هنگام عبور) ──
                if hand_box is not None:
                    hx1, hy1, hx2, hy2 = map(int, hand_box)
                    hc = (0, 255, 100) if hand_crossed else (255, 180, 50)
                    cv2.rectangle(display, (hx1, hy1), (hx2, hy2), hc, 2)
                    cv2.circle(display, (hand_cx, hand_cy), 7, (0, 255, 200), -1)
                    cv2.putText(display, "HAND",
                                (hx1, hy1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                                0.5, hc, 2)

                # ── اشیای ترک شده (آبی) ──
                if tracked is not None and len(tracked) > 0:
                    for i in range(len(tracked)):
                        tx1, ty1, tx2, ty2 = map(int, tracked.xyxy[i])
                        tid = tracked.tracker_id[i] if tracked.tracker_id is not None else 0
                        conf = tracked.confidence[i] if tracked.confidence is not None else 0
                        cls_id = tracked.class_id[i] if tracked.class_id is not None else -1
                        name = results.names.get(cls_id, "obj") if results.names else "obj"

                        # Near hand? Green. Otherwise blue.
                        near_hand = False
                        if hand_box is not None:
                            ov = boxes_overlap([tx1, ty1, tx2, ty2], hand_box)
                            if ov > 0.1:
                                near_hand = True

                        oc = (0, 220, 100) if near_hand else (255, 160, 40)
                        cv2.rectangle(display, (tx1, ty1), (tx2, ty2), oc, 2)
                        label = f"#{tid} {name} {conf:.0%}"
                        cv2.putText(display, label,
                                    (tx1, ty1 - 8), cv2.FONT_HERSHEY_SIMPLEX,
                                    0.45, oc, 2)

                # ── فلش ──
                display = self.flash.draw(display)

                # ── پنل فاکتور ──
                display = self._draw_receipt(display, W, H)

                if writer:
                    writer.write(display)
                cv2.imshow("Checkout Counter", display)

                k = cv2.waitKey(1) & 0xFF
                if k == ord('q'):
                    break
                elif k == ord('r'):
                    self._reset()

        except KeyboardInterrupt:
            pass
        finally:
            cap.release()
            if writer:
                writer.release()
            cv2.destroyAllWindows()
            self._summary()

    def _add_item(self, cx, cy, source):
        """Add new item from either system."""
        self.item_count += 1
        price = random.choice([15, 23, 35, 42, 55, 67, 78, 89,
                                95, 110, 125, 145, 165, 185,
                                210, 250, 295, 320, 350]) * 1000
        name = f"محصول شماره {self.item_count}"
        self.receipt.append((name, price, source))
        self.total += price
        self.flash.add(cx, cy, self.item_count, source)

    def _draw_receipt(self, frame, W, H):
        M = 10
        PW = min(480, W - 20)
        ROW = 36
        MAX_R = min(len(self.receipt), 10)
        PH = 95 + 55 + MAX_R * ROW + 30 + 65 + 50 + 35
        PH = max(PH, 300)
        PH = min(PH, H - 20)
        PX, PY = M, M
        R = PX + PW

        frame = glass(frame, PX, PY, PW, PH)

        # عنوان
        frame = put(frame, "صندوق فروشگاه",
                    R - 18, PY + 10, size=40, color=(90, 220, 255), anchor="rt")

        sy = PY + 65
        cv2.line(frame, (PX + 15, sy), (R - 15, sy), (90, 160, 220), 2)

        # تعداد
        cy = sy + 10
        frame = put(frame, f"تعداد محصولات تشخیص داده شده:  {self.item_count}",
                    R - 18, cy, size=24, color=(255, 255, 130), anchor="rt")

        # جزئیات سیستم
        cy2 = cy + 30
        frame = put(frame,
                    f"🖐️ دست: {self.hand_cross_count}    "
                    f"📦 شیء: {self.obj_cross_count}",
                    R - 18, cy2, size=18, color=(160, 180, 210), anchor="rt")

        # لیست
        ly = cy2 + 35
        visible = self.receipt[-MAX_R:] if MAX_R > 0 else []
        base = max(0, len(self.receipt) - MAX_R)

        for i, (name, price, src) in enumerate(visible):
            ry = ly + i * ROW
            if ry + ROW > PY + PH - 100:
                break
            idx = base + i + 1

            if i % 2 == 0:
                ov = frame.copy()
                cv2.rectangle(ov, (PX + 6, ry - 4),
                              (R - 6, ry + ROW - 6), (40, 50, 70), -1)
                cv2.addWeighted(ov, 0.35, frame, 0.65, 0, frame)

            # Source icon
            icon = "🖐️" if src == "hand" else "📦"
            frame = put(frame, f"{icon}  {name}",
                        R - 18, ry, size=20,
                        color=(230, 235, 255), anchor="rt")

            frame = put(frame, f"{price:,} تومان",
                        PX + 18, ry, size=20,
                        color=(100, 255, 140), anchor="lt")

        # جمع کل
        ty = PY + PH - 90
        cv2.line(frame, (PX + 12, ty), (R - 12, ty), (60, 220, 120), 3)
        frame = put(frame, f"جمع کل:   {self.total:,}   تومان",
                    R - 18, ty + 12, size=32,
                    color=(60, 255, 140), anchor="rt")

        frame = put(frame, "سیستم دوگانه  |  R = ریست    Q = خروج",
                    PX + PW // 2, PY + PH - 22, size=14,
                    color=(100, 110, 140), anchor="ct")

        return frame

    def _reset(self):
        self.hand_prev_side = None
        self.hand_cooldown = 0
        self.hand_max_pos = 0
        self.hand_max_neg = 0
        self.hand_last_d = 0
        self.hand_cross_count = 0
        self.obj_sides.clear()
        self.obj_cooldowns.clear()
        self.obj_cross_count = 0
        self.item_count = 0
        self.receipt.clear()
        self.total = 0
        self.flash.events.clear()
        self.last_hand_cross_frame = -999
        self.last_obj_cross_frame = -999
        if self.tracker:
            self.tracker.reset()
        log.info("🔄 ریست شد")

    def _summary(self):
        log.info("=" * 50)
        log.info(f"  تعداد محصولات: {self.item_count}")
        log.info(f"    🖐️ تشخیص دست: {self.hand_cross_count}")
        log.info(f"    📦 تشخیص شیء: {self.obj_cross_count}")
        log.info(f"  جمع کل: {self.total:,} تومان")
        if self.receipt:
            log.info("  ─── فاکتور ───")
            for i, (name, price, src) in enumerate(self.receipt, 1):
                icon = "🖐️" if src == "hand" else "📦"
                log.info(f"    {icon} {name} — {price:,} تومان")
        log.info("=" * 50)


def main():
    if not HAS_PIL:
        print("❌ pip install Pillow")
        sys.exit(1)
    if not HAS_SV:
        print("❌ pip install supervision")
        sys.exit(1)

    has_vazir = os.path.exists(str(SCRIPT_DIR / "Vazirmatn-Bold.ttf"))
    if not has_vazir:
        print("💡 فونت وزیرمتن:")
        print("   curl -L -o Vazirmatn-Bold.ttf "
              "https://github.com/rastikerdar/vazirmatn/raw/master/"
              "fonts/ttf/Vazirmatn-Bold.ttf")

    p = argparse.ArgumentParser()
    p.add_argument("--source", default="0")
    p.add_argument("--output", default=None)
    p.add_argument("--model", default=None)
    p.add_argument("--config", default="config.json")
    p.add_argument("--configure", action="store_true")
    p.add_argument("--direction", choices=["up", "down"], default=None)
    args = p.parse_args()

    src = args.source
    try:
        src = int(src)
    except ValueError:
        pass

    cfg = Config.load(args.config)
    if args.model:
        cfg.model_path = args.model
    if args.direction:
        cfg.count_direction = args.direction

    if args.configure:
        cap = cv2.VideoCapture(src)
        ret, frame = cap.read()
        cap.release()
        if not ret:
            log.error("Cannot read frame")
            sys.exit(1)
        line = Configurator(frame).run()
        if line:
            cfg.counting_line = line
        cfg.save(args.config)

    CheckoutCounter(src, cfg, output=args.output).run()


if __name__ == "__main__":
    main()