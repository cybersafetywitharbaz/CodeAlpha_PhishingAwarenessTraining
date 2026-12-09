#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CodeAlpha Internship — Task 2: Phishing Awareness Training
Builds a polished PDF slide deck (16:9) in simple Urdu (Urdu script) mixed
with easy English, for ordinary Pakistani users.

Author : Arbaz Ahmed Naveed
Program: CodeAlpha Cyber Security Internship (10 Dec 2026 – 10 Jan 2027)
Tools  : reportlab, arabic-reshaper, python-bidi, Noto Naskh Arabic font
         (all free / open source). No real person's data, no real malicious
         links — every scam example is invented and labelled EXAMPLE / مثال.
"""

import os
import arabic_reshaper
from bidi.algorithm import get_display
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader  # noqa: F401  (kept for future art)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Phishing-Awareness-Training-Arbaz-Ahmed-Naveed.pdf")

FONT_DIR = "/usr/share/fonts/truetype/noto"
pdfmetrics.registerFont(TTFont("Urdu", os.path.join(FONT_DIR, "NotoNaskhArabic-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Urdu-Bold", os.path.join(FONT_DIR, "NotoNaskhArabic-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Urdu-SemiBold", os.path.join(FONT_DIR, "NotoNaskhArabic-SemiBold.ttf")))

# ---------------------------------------------------------------- palette
NAVY = HexColor("#0F2A4A")
NAVY2 = HexColor("#16395E")
NAVY3 = HexColor("#1E4A73")
GOLD = HexColor("#C9A227")
GOLD_L = HexColor("#E8C84A")
INK = HexColor("#1B2A3A")
GREY = HexColor("#5A6B7C")
LIGHT = HexColor("#F2F5F8")
CARD = HexColor("#FFFFFF")
RED = HexColor("#B3261E")
RED_BG = HexColor("#FDECEA")
GREEN = HexColor("#1B7A3D")
GREEN_BG = HexColor("#E6F4EA")
AMBER_BG = HexColor("#FFF4D6")
AMBER = HexColor("#8A6100")

W, H = 960, 540  # 16:9 slide, points

# ---------------------------------------------------------------- RTL text
RESHAPER = arabic_reshaper.ArabicReshaper(
    configuration={"delete_harakat": False, "support_ligatures": True})


def rt(text):
    """Reshape + reorder Urdu/Arabic-script text for correct display."""
    if not text:
        return ""
    return get_display(RESHAPER.reshape(text))


def wrap_rtl(text, font, size, max_w):
    """Wrap an RTL string into lines that fit max_w (measured on display form)."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if pdfmetrics.stringWidth(rt(trial), font, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_rtl(c, text, x_right, y, font="Urdu", size=16, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawRightString(x_right, y, rt(text))


def draw_ltr(c, text, x, y, font="Helvetica", size=14, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x, y, text)


def bullets_rtl(c, items, x_right, y_top, max_w, size=17, gap=34, font="Urdu",
                bullet_color=GOLD, text_color=INK, line_gap=24):
    """Draw a list of RTL bullets; returns y after the last line."""
    y = y_top
    for item in items:
        lines = wrap_rtl(item, font, size, max_w - 26)
        for i, line in enumerate(lines):
            draw_rtl(c, line, x_right - 26, y, font, size, text_color)
            if i == 0:
                c.setFillColor(bullet_color)
                c.circle(x_right - 6, y + size * 0.35, 5, stroke=0, fill=1)
            y -= line_gap
        y -= (gap - line_gap)
    return y


def bullets_ltr(c, items, x, y_top, max_w, size=15, gap=30, font="Helvetica-Bold",
                bullet_color=GOLD, text_color=INK, line_gap=20):
    y = y_top
    for item in items:
        c.setFillColor(bullet_color)
        c.circle(x + 6, y + 5, 5, stroke=0, fill=1)
        c.setFont(font, size)
        c.setFillColor(text_color)
        c.drawString(x + 22, y, item)
        y -= gap
    return y


# ---------------------------------------------------------------- slide frame
def header(c, num, total, kicker_en, title_ur, title_en=""):
    """Navy header band + gold rule + slide number footer."""
    c.setFillColor(NAVY)
    c.rect(0, H - 108, W, 108, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.rect(0, H - 112, W, 4, stroke=0, fill=1)
    draw_ltr(c, kicker_en, 48, H - 42, "Helvetica-Bold", 12, GOLD_L)
    draw_rtl(c, title_ur, W - 48, H - 82, "Urdu-Bold", 30, white)
    if title_en:
        draw_ltr(c, title_en, 48, H - 82, "Helvetica-Bold", 15, HexColor("#BFD2E4"))
    c.setFillColor(GREY)
    c.setFont("Helvetica", 11)
    c.drawString(48, 26, "Phishing Awareness Training  |  CodeAlpha Cyber Security Internship")
    c.drawRightString(W - 48, 26, f"{num} / {total}")
    c.setFillColor(GOLD)
    c.rect(48, 36, W - 96, 1, stroke=0, fill=1)


def footer_note(c, text_ur):
    draw_rtl(c, text_ur, W - 48, 52, "Urdu", 12, GREY)


def card(c, x, y, w, h, fill=CARD):
    c.setFillColor(fill)
    c.roundRect(x, y, w, h, 10, stroke=0, fill=1)
    c.setStrokeColor(HexColor("#D7DEE6"))
    c.setLineWidth(0.75)
    c.roundRect(x, y, w, h, 10, stroke=1, fill=0)


def section_label(c, text, x, y):
    c.setFillColor(GOLD)
    c.roundRect(x, y, pdfmetrics.stringWidth(text, "Helvetica-Bold", 11) + 18, 22, 11,
                stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x + 9, y + 7.5, text)


# ---------------------------------------------------------------- the deck
slides = []
TOTAL = 20


def slide_title(c):
    # Navy background, gold frame
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.roundRect(28, 28, W - 56, H - 56, 14, stroke=1, fill=0)
    c.setFillColor(GOLD)
    c.rect(120, H - 150, 60, 4, stroke=0, fill=1)
    c.setFillColor(GOLD_L)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(W / 2, H - 120, "CODEALPHA  •  CYBER SECURITY INTERNSHIP")
    draw_rtl(c, "فشنگ سے بچاؤ کی تربیت", W / 2 + 190, H - 215, "Urdu-Bold", 54, white)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 34)
    c.drawCentredString(W / 2, H - 268, "Phishing Awareness Training")
    c.setFillColor(HexColor("#BFD2E4"))
    c.setFont("Helvetica", 17)
    c.drawCentredString(W / 2, H - 302,
                        "Stay Safe Online  •  Apni aur apne paisay ki hifazat karein")
    c.setFillColor(GOLD)
    c.rect(W / 2 - 110, H - 348, 220, 1.5, stroke=0, fill=1)
    draw_rtl(c, "عام صارفین کے لیے آسان اور عملی رہنمائی", W / 2 + 170, H - 388,
             "Urdu", 20, white)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 17)
    c.drawCentredString(W / 2, 128, "Presented by:  Arbaz Ahmed Naveed")
    c.setFillColor(HexColor("#BFD2E4"))
    c.setFont("Helvetica", 14)
    c.drawCentredString(W / 2, 100, "CodeAlpha Cyber Security Internship  •  10 December 2026 – 10 January 2027")
    c.drawCentredString(W / 2, 76, "Free training material  •  For awareness only — no real links or personal data used")


slides.append(slide_title)


def s02_what_is(c):
    header(c, 2, TOTAL, "01  •  BASICS", "فشنگ کیا ہے؟", "What is Phishing?")
    draw_rtl(c, "فشنگ ایک آن لائن دھوکہ ہے جس میں چور خود کو بینک، کمپنی یا سرکاری ادارہ ظاہر کر کے",
             W - 48, H - 160, "Urdu", 18, INK)
    draw_rtl(c, "آپ سے آپ کا پاس ورڈ، او ٹی پی، یا بینک کی معلومات حاصل کرنے کی کوشش کرتا ہے۔",
             W - 48, H - 190, "Urdu", 18, INK)
    card(c, 48, 236, 864, 96)
    draw_rtl(c, "سادہ الفاظ میں: فشنگ = جعلی پیغام + جعلی لنک + آپ کا اعتماد = چوری",
             W - 48, 300, "Urdu-Bold", 20, NAVY)
    c.setFont("Helvetica", 15)
    c.setFillColor(GREY)
    c.drawCentredString(W / 2, 268, "Phishing = Fake message + Fake link + Your trust = Theft")
    bullets_rtl(c, [
        "یہ پیغام ایس ایم ایس، واٹس ایپ، ای میل یا فیس بک پر آ سکتا ہے۔",
        "چور آپ کو ڈرا کر یا لالچ دے کر جلدی فیصلہ کروانا چاہتا ہے۔",
        "اس کا مقصد آپ کا پیسہ، اکاؤنٹ یا ذاتی معلومات چرانا ہوتا ہے۔",
        "فشنگ کرنے والا ہمیشہ کسی اور کا نام استعمال کرتا ہے — کبھی اپنا نہیں۔",
    ], W - 48, 200, 864, size=17)
    footer_note(c, "یاد رکھیں: اصل بینک یا کمپنی کبھی میسج میں پاس ورڈ یا او ٹی پی نہیں مانگتی۔")


slides.append(s02_what_is)


def s03_why_pk(c):
    header(c, 3, TOTAL, "02  •  WHY IT MATTERS", "پاکستان میں فشنگ کیوں خطرناک ہے؟",
           "Why Phishing Matters in Pakistan")
    bullets_rtl(c, [
        "پاکستان میں لاکھوں لوگ موبائل والٹ اور بینک ایپس روزانہ استعمال کرتے ہیں۔",
        "چور جعلی ایس ایم ایس بھیج کر کہتے ہیں: “آپ کا اکاؤنٹ بلاک ہو رہا ہے”۔",
        "جعلی انعامی لنک: “آپ نے 50,000 روپے جیت لیے ہیں” — یہ ہمیشہ جھوٹ ہوتا ہے۔",
        "ایک غلط کلک سے بینک اکاؤنٹ خالی ہو سکتا ہے، اور پیسہ واپس ملنا بہت مشکل ہوتا ہے۔",
        "جعلی سرکاری پیغامات (ٹیکس، بجلی کا بل، پولیس) بھی عام ہو گئے ہیں۔",
    ], W - 48, H - 160, 864, size=17)
    card(c, 48, 66, 864, 74, fill=AMBER_BG)
    draw_rtl(c, "اچھی خبر: فشنگ سے بچنا مشکل نہیں — بس چند عادتیں اپنانی ہیں، جو اس ٹریننگ میں سیکھیں گے۔",
             W - 48, 112, "Urdu-Bold", 17, AMBER)
    footer_note(c, "یہ ٹریننگ آگاہی کے لیے ہے — کوئی حقیقی لنک یا ذاتی معلومات استعمال نہیں کی گئیں۔")


slides.append(s03_why_pk)


def s04_signs(c):
    header(c, 4, TOTAL, "03  •  SPOT IT", "فشنگ کی پہچان — 7 سرخ جھنڈے",
           "Recognise It — 7 Red Flags")
    signs = [
        ("Urgency", "“ابھی کریں، ورنہ اکاؤنٹ بند!” — جلدی کا دباؤ ہمیشہ شک کی علامت ہے۔"),
        ("Too good to be true", "مفت انعام، لاٹری یا نوکری کا وعدہ — بغیر کچھ کیے کچھ نہیں ملتا۔"),
        ("Unknown sender", "نامعلوم نمبر یا عجیب ای میل ایڈریس سے پیغام۔"),
        ("Bad spelling", "ٹوٹی پھوٹی اردو، غلط انگریزی، یا عجیب الفاظ۔"),
        ("Suspicious link", "لنک چھوٹا یا عجیب ہو، یا بینک کے نام سے ملتا جلتا غلط نام ہو۔"),
        ("Asks for OTP / password", "کوئی بھی اصل ادارہ کبھی او ٹی پی یا پاس ورڈ نہیں مانگتا۔"),
        ("Attachment", "نامعلوم فائل — کبھی نہ کھولیں۔"),
    ]
    y = H - 150
    for i, (t_en, t_ur) in enumerate(signs, 1):
        card(c, 48, y - 34, 864, 40)
        c.setFillColor(RED)
        c.setFont("Helvetica-Bold", 15)
        c.drawString(66, y - 22, f"{i}.")
        draw_ltr(c, t_en, 92, y - 22, "Helvetica-Bold", 14, NAVY)
        draw_rtl(c, t_ur, W - 66, y - 22, "Urdu", 15, INK)
        y -= 48
    footer_note(c, "ان میں سے ایک بھی علامت نظر آئے تو رک جائیں — لنک پر کلک نہ کریں۔")


slides.append(s04_signs)


def s05_fake_sites(c):
    header(c, 5, TOTAL, "04  •  FAKE WEBSITES", "جعلی ویب سائٹس اور ملتے جلتے نام",
           "Fake Websites & Lookalike Domains")
    draw_rtl(c, "چور اصل ویب سائٹ کی ہو بہو نقل بنا لیتے ہیں — فرق صرف ایڈریس میں ہوتا ہے۔",
             W - 48, H - 138, "Urdu", 18, INK)
    # comparison table
    card(c, 48, 272, 420, 108, fill=GREEN_BG)
    draw_rtl(c, "اصل", 450, 360, "Urdu-Bold", 17, GREEN)
    draw_ltr(c, "jazzcash.com.pk", 72, 328, "Helvetica-Bold", 16, GREEN)
    draw_ltr(c, "easypaisa.com.pk", 72, 298, "Helvetica-Bold", 16, GREEN)
    card(c, 492, 272, 420, 108, fill=RED_BG)
    draw_rtl(c, "جعلی (مثال)", W - 48, 360, "Urdu-Bold", 17, RED)
    draw_ltr(c, "jazzcash-pk-login.com", 516, 328, "Helvetica-Bold", 16, RED)
    draw_ltr(c, "easypaisa-reward.net", 516, 298, "Helvetica-Bold", 16, RED)
    draw_rtl(c, "اوپر والے نام صرف مثال ہیں — یہ جعلی لنک نہیں ہیں، صرف یہ دکھانے کے لیے کہ چور نام کیسے بدلتے ہیں۔",
             W - 48, 248, "Urdu", 13, GREY)
    bullets_rtl(c, [
        "لنک پر کلک کرنے سے پہلے ایڈریس کو غور سے پڑھیں — ایک حرف کا فرق بھی جعلی ہونے کی علامت ہے۔",
        "اضافی لفظ یا غلط ہجے دیکھیں تو سمجھیں یہ جعلی ہے۔",
        "بینک یا والٹ کی ویب سائٹ ہمیشہ خود ٹائپ کریں یا سرکاری ایپ استعمال کریں۔",
        "گوگل سے “بینک لاگ ان” تلاش کر کے پہلے لنک پر کلک نہ کریں — اشتہار بھی جعلی ہو سکتا ہے۔",
    ], W - 48, 210, 864, size=16)
    footer_note(c, "صحیح طریقہ: ایپ خود کھولیں، میسج والے لنک سے کبھی لاگ ان نہ کریں۔")


slides.append(s05_fake_sites)


def s06_social_eng(c):
    header(c, 6, TOTAL, "05  •  SOCIAL ENGINEERING", "سوشل انجینئرنگ — دماغ سے کھیلنے کی چالیں",
           "Social Engineering Tricks")
    tricks = [
        ("Fear", "“آپ کا اکاؤنٹ بلاک ہو رہا ہے!” — ڈر میں انسان سوچے بغیر کلک کرتا ہے۔"),
        ("Greed", "“مبارک ہو! آپ نے انعام جیت لیا” — مفت کا انعام ہمیشہ جال ہوتا ہے۔"),
        ("Trust", "“میں بینک سے بول رہا ہوں” — فون پر کوئی بھی کچھ بھی کہہ سکتا ہے۔"),
        ("Urgency", "“صرف 2 گھنٹے باقی ہیں” — وقت کا دباؤ سوچنے نہیں دیتا۔"),
        ("Help", "“میں آپ کی مدد کر رہا ہوں، بس او ٹی پی بتا دیں” — مدد کے بہانے چوری۔"),
        ("Authority", "سرکاری ادارے، پولیس یا مشہور کمپنی کا نام استعمال کر کے ڈرانا۔"),
    ]
    y = H - 162
    for i in range(0, 6, 2):
        for j, (t_en, t_ur) in enumerate(tricks[i:i + 2]):
            x = 48 + j * 442
            card(c, x, y - 96, 422, 96)
            draw_ltr(c, t_en, x + 18, y - 28, "Helvetica-Bold", 14, NAVY)
            lines = wrap_rtl(t_ur, "Urdu", 15, 386)
            yy = y - 54
            for ln in lines:
                draw_rtl(c, ln, x + 404, yy, "Urdu", 15, INK)
                yy -= 22
        y -= 112
    footer_note(c, "چور کی سب سے بڑی طاقت آپ کی جلد بازی ہے — رک کر سوچنا ہی سب سے بڑا دفاع ہے۔")


slides.append(s06_social_eng)


def s07_example_sms(c):
    header(c, 7, TOTAL, "06  •  EXAMPLES", "مثالیں — جعلی پیغامات کیسے لگتے ہیں",
           "Real-Style Examples (All Invented)")
    section_label(c, "EXAMPLE 1  •  MISAL", 48, H - 150)
    # phone mock 1
    c.setFillColor(NAVY)
    c.roundRect(48, 120, 400, 258, 16, stroke=0, fill=1)
    c.setFillColor(white)
    c.roundRect(60, 296, 376, 70, 10, stroke=0, fill=1)
    draw_rtl(c, "پیارے صارف! آپ کا بینک اکاؤنٹ بلاک ہونے والا ہے۔", 424, 348, "Urdu-Bold", 14, INK)
    draw_rtl(c, "فوری تصدیق کے لیے یہاں کلک کریں:", 424, 324, "Urdu", 13, INK)
    draw_ltr(c, "bank-verify-pk.xyz/login", 72, 306, "Helvetica-Bold", 13, RED)
    draw_rtl(c, "یہ جعلی ہے! بینک کبھی ایسا میسج نہیں بھیجتا۔", 424, 240, "Urdu-Bold", 15, GOLD_L)
    draw_rtl(c, "اصل بینک آپ کو لنک نہیں بھیجتا، اور کبھی", 424, 214, "Urdu", 14, white)
    draw_rtl(c, "او ٹی پی یا پاس ورڈ نہیں مانگتا۔", 424, 192, "Urdu", 14, white)
    draw_rtl(c, "کیا کریں؟ میسج ڈیلیٹ کریں، بینک کو سرکاری نمبر پر اطلاع دیں۔", 424, 160, "Urdu", 13, HexColor("#BFD2E4"))
    # example 2
    section_label(c, "EXAMPLE 2  •  MISAL", 492, H - 150)
    c.setFillColor(NAVY)
    c.roundRect(492, 120, 420, 258, 16, stroke=0, fill=1)
    c.setFillColor(white)
    c.roundRect(504, 296, 396, 70, 10, stroke=0, fill=1)
    draw_rtl(c, "مبارک ہو! آپ نے 50,000 روپے کا انعام جیت لیا ہے!", 888, 348, "Urdu-Bold", 14, INK)
    draw_rtl(c, "انعام لینے کے لیے لنک پر کلک کریں اور فیس جمع کروائیں۔", 888, 324, "Urdu", 13, INK)
    draw_ltr(c, "win-prize-free.xyz/claim", 516, 306, "Helvetica-Bold", 13, RED)
    draw_rtl(c, "یہ جعلی ہے! انعام کے لیے کبھی فیس نہیں لی جاتی۔", 888, 240, "Urdu-Bold", 15, GOLD_L)
    draw_rtl(c, "آپ نے کسی مقابلے میں حصہ ہی نہیں لیا — تو انعام کیسا؟", 888, 214, "Urdu", 14, white)
    draw_rtl(c, "کیا کریں؟ لنک نہ کھولیں، نمبر بلاک کریں اور رپورٹ کریں۔", 888, 160, "Urdu", 13, HexColor("#BFD2E4"))
    draw_rtl(c, "نوٹ: اوپر دونوں پیغامات اور لنک فرضی ہیں — صرف سمجھانے کے لیے بنائے گئے ہیں۔",
             W - 48, 92, "Urdu-Bold", 14, RED)


slides.append(s07_example_sms)


def s08_example_login(c):
    header(c, 8, TOTAL, "06  •  EXAMPLES", "مثال 3 — جعلی لاگ ان پیج",
           "Example 3 — Lookalike Login Page")
    # fake login mock
    c.setFillColor(NAVY)
    c.roundRect(48, 150, 520, 240, 14, stroke=0, fill=1)
    c.setFillColor(NAVY2)
    c.roundRect(60, 348, 496, 30, 8, stroke=0, fill=1)
    draw_ltr(c, "jazzcash-login-free.com", 74, 357, "Helvetica", 13, HexColor("#FF9D94"))
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(308, 316, "JazzCash  Login")
    c.setStrokeColor(HexColor("#5A7A9C"))
    c.setFillColor(white)
    c.roundRect(88, 258, 440, 34, 8, stroke=1, fill=1)
    c.roundRect(88, 212, 440, 34, 8, stroke=1, fill=1)
    draw_ltr(c, "Mobile Number", 100, 270, "Helvetica", 13, GREY)
    draw_ltr(c, "MPIN / Password", 100, 224, "Helvetica", 13, GREY)
    c.setFillColor(GOLD)
    c.roundRect(88, 164, 440, 34, 8, stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(308, 175, "LOGIN")
    # right side: what's wrong
    draw_rtl(c, "اس پیج میں کیا غلط ہے؟", W - 48, H - 170, "Urdu-Bold", 20, RED)
    bullets_rtl(c, [
        "ایڈریس غلط ہے — اس میں اضافی الفاظ شامل ہیں، اصل ایڈریس ایسا نہیں ہوتا۔",
        "یہ پیج میسج والے لنک سے کھلا — اصل ایپ سے نہیں۔",
        "پیج آپ کا موبائل نمبر اور خفیہ کوڈ مانگ رہا ہے — یہی چور چاہتا ہے۔",
        "اصل ایپ میں کبھی ایسا لنک نہیں آتا۔",
    ], W - 48, H - 206, 330, size=15)
    draw_rtl(c, "اصول: لاگ ان ہمیشہ سرکاری ایپ یا خود ٹائپ کی ہوئی ویب سائٹ سے کریں۔",
             W - 48, 120, "Urdu-Bold", 16, NAVY)
    footer_note(c, "یہ جعلی پیج صرف مثال ہے — اس کا کوئی حقیقی لنک موجود نہیں۔")


slides.append(s08_example_login)


def s09_best_practices(c):
    header(c, 9, TOTAL, "07  •  STAY SAFE", "محفوظ رہنے کے 6 سنہری اصول",
           "Best Practices — 6 Golden Rules")
    rules = [
        ("بھیجنے والا چیک کریں", "Check the sender", "نامعلوم نمبر یا عجیب ای میل سے آیا پیغام؟ پہلے تصدیق کریں۔"),
        ("نامعلوم لنک پر کلک نہ کریں", "Never click unknown links", "لنک مشکوک لگے تو نہ کھولیں — ایپ خود کھول کر دیکھیں۔"),
        ("سرکاری ایپ / نمبر سے تصدیق کریں", "Verify via official app", "سرکاری ایپ کھولیں یا کارڈ پر لکھا نمبر استعمال کریں۔"),
        ("دو مرحلہ تصدیق آن کریں", "Turn on 2FA", "دو مرحلہ تصدیق ہر اہم اکاؤنٹ پر آن کریں۔"),
        ("او ٹی پی / پاس ورڈ کبھی شیئر نہ کریں", "Never share OTP / password", "بینک افسر بھی مانگے تو نہ دیں — یہ آپ کی ذاتی چابی ہے۔"),
        ("مضبوط، الگ پاس ورڈ رکھیں", "Strong, unique passwords", "ہر اکاؤنٹ کا الگ پاس ورڈ، اور پاس ورڈ مینیجر استعمال کریں۔"),
    ]
    y = H - 158
    for i, (t_ur, t_en, d_ur) in enumerate(rules, 1):
        card(c, 48, y - 36, 864, 44)
        c.setFillColor(GOLD)
        c.circle(66, y - 14, 15, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 15)
        c.drawCentredString(66, y - 19, str(i))
        draw_ltr(c, t_en, 92, y - 14, "Helvetica-Bold", 13, NAVY)
        draw_rtl(c, t_ur + "  —  " + d_ur, W - 66, y - 14, "Urdu", 15, INK)
        y -= 54
    footer_note(c, "یہ چھ اصول یاد رکھ لیں — یہی آپ کی سب سے مضبوط حفاظت ہیں۔")


slides.append(s09_best_practices)


def s10_if_scammed(c):
    header(c, 10, TOTAL, "08  •  IF IT HAPPENS", "اگر کلک کر دیا یا دھوکہ ہو گیا — کیا کریں؟",
           "What To Do If You Clicked or Got Scammed")
    steps = [
        ("گھبرائیں نہیں، فوراً عمل کریں", "Don't panic — act fast", "جلدی کرنا نقصان کم کرتا ہے۔"),
        ("انٹرنیٹ بند کریں، کچھ نہ بھریں", "Go offline, enter nothing", "اگر پیج کھل گیا ہے تو کوئی معلومات نہ لکھیں۔"),
        ("پاس ورڈ فوراً بدلیں", "Change passwords now", "متاثرہ اکاؤنٹ اور اس سے جڑے اکاؤنٹس کا پاس ورڈ بدلیں۔"),
        ("بینک کو فوراً کال کریں", "Call your bank at once", "کارڈ بلاک کروائیں — نمبر کارڈ کے پیچھے یا سرکاری ویب سائٹ سے لیں۔"),
        ("ثبوت محفوظ کریں", "Save the evidence", "میسج، نمبر، لنک اور ٹرانزیکشن کا اسکرین شاٹ سنبھال کر رکھیں۔"),
        ("رپورٹ کریں", "Report it", "ایف آئی اے ہیلپ لائن 1991 یا 1799 پر کال کریں۔"),
    ]
    y = H - 158
    for i, (t_ur, t_en, d_ur) in enumerate(steps, 1):
        card(c, 48, y - 36, 864, 44)
        c.setFillColor(RED if i in (4, 6) else NAVY)
        c.circle(66, y - 14, 15, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 15)
        c.drawCentredString(66, y - 19, str(i))
        draw_ltr(c, t_en, 92, y - 14, "Helvetica-Bold", 13, NAVY)
        draw_rtl(c, t_ur + "  —  " + d_ur, W - 66, y - 14, "Urdu", 14, INK)
        y -= 54
    footer_note(c, "ہیلپ لائن نمبر ہمیشہ سرکاری ویب سائٹ سے تصدیق کر کے استعمال کریں۔")


slides.append(s10_if_scammed)

# ---------------------------------------------------------------- quiz data
# (question_ur, [4 options in Urdu], correct_index, explanation_ur)
QUIZ = [
    ("فشنگ کا مطلب کیا ہے؟",
     ["آن لائن مچھلی پکڑنا",
      "جعلی پیغام سے پاس ورڈ یا پیسہ چرانا",
      "انٹرنیٹ کی رفتار بڑھانا",
      "موبائل کی بیٹری بچانا"],
     1, "فشنگ میں چور جعلی پیغام یا لنک سے آپ کی معلومات چراتا ہے۔"),
    ("بینک کا افسر فون پر آپ سے او ٹی پی مانگے تو کیا کریں؟",
     ["فوراً بتا دیں",
      "پہلے او ٹی پی لکھ کر بھیجیں",
      "کبھی نہ بتائیں — بینک کبھی او ٹی پی نہیں مانگتا",
      "او ٹی پی کا آدھا حصہ بتا دیں"],
     2, "اصل بینک کبھی بھی فون، میسج یا ای میل پر او ٹی پی نہیں مانگتا۔"),
    ("کون سا لنک اصلی لگتا ہے؟",
     ["jazzcash.com.pk",
      "jazzcash-free-reward.com",
      "jazzcash-login-pk.xyz",
      "jazzcashh.com"],
     0, "اصل ایڈریس میں کوئی اضافی لفظ نہیں ہوتا — اضافی لفظ یا غلط ہجے جعلی کی علامت ہے۔"),
    ("میسج آئے: “آپ نے 50,000 روپے جیت لیے!” — درست ردعمل کیا ہے؟",
     ["فوراً لنک کھول کر انعام لیں",
      "فیس جمع کروا کر انعام لیں",
      "لنک نہ کھولیں، میسج ڈیلیٹ کریں اور نمبر رپورٹ کریں",
      "اپنا بینک اکاؤنٹ نمبر بھیج دیں"],
     2, "بغیر مقابلے کے انعام نہیں ملتا — یہ ہمیشہ دھوکہ ہوتا ہے۔"),
    ("“آپ کا اکاؤنٹ 2 گھنٹے میں بلاک ہو جائے گا” — یہ کون سی چال ہے؟",
     ["دوستی",
      "جلد بازی / ڈر کا دباؤ",
      "انعام",
      "تکنیکی مدد"],
     1, "چور جلدی کا دباؤ ڈال کر آپ کو سوچے بغیر کلک کروانا چاہتا ہے۔"),
    ("دو مرحلہ تصدیق کا فائدہ کیا ہے؟",
     ["موبائل تیز چلتا ہے",
      "پاس ورڈ چوری ہو بھی جائے تو اکاؤنٹ محفوظ رہتا ہے",
      "انٹرنیٹ مفت ملتا ہے",
      "فون کی بیٹری بچتی ہے"],
     1, "دو مرحلہ تصدیق میں دوسرا کوڈ بھی چاہیے ہوتا ہے، اس لیے چور صرف پاس ورڈ سے اندر نہیں آ سکتا۔"),
    ("نامعلوم نمبر سے واٹس ایپ پر لنک آئے تو کیا کریں؟",
     ["فوراً کھول کر دیکھیں",
      "دوستوں کو بھیج دیں",
      "نہ کھولیں — پہلے بھیجنے والے کی تصدیق کریں",
      "اپنا پاس ورڈ بھیج کر تصدیق کریں"],
     2, "نامعلوم لنک کبھی نہ کھولیں؛ ضرورت ہو تو سرکاری ایپ خود کھولیں۔"),
    ("لاگ ان کے لیے سب سے محفوظ طریقہ کون سا ہے؟",
     ["میسج والے لنک سے لاگ ان کرنا",
      "گوگل اشتہار والے لنک سے لاگ ان کرنا",
      "سرکاری ایپ کھول کر یا ایڈریس خود ٹائپ کر کے لاگ ان کرنا",
      "دوست کے بھیجے لنک سے لاگ ان کرنا"],
     2, "سرکاری ایپ یا خود ٹائپ کیا ہوا ایڈریس ہی محفوظ ہے۔"),
    ("غلطی سے مشکوک لنک پر کلک کر دیا — پہلا قدم کیا ہے؟",
     ["فون بند کر کے سو جائیں",
      "کوئی معلومات نہ بھریں، پاس ورڈ بدلیں اور بینک کو اطلاع دیں",
      "لنک سب کو بھیج دیں",
      "اپنا او ٹی پی چور کو بھیج دیں"],
     1, "کچھ نہ بھریں، فوراً پاس ورڈ بدلیں اور بینک کو اطلاع دیں۔"),
    ("فشنگ کی شکایت پاکستان میں کہاں درج کی جا سکتی ہے؟",
     ["کسی بھی جعلی نمبر پر",
      "ایف آئی اے سائبر کرائم ہیلپ لائن 1991 پر",
      "فیس بک کمنٹ میں",
      "کہیں بھی نہیں — رپورٹ ممکن نہیں"],
     1, "ایف آئی اے ہیلپ لائن 1991 سرکاری ذریعہ ہے — شکایت سرکاری پورٹل پر بھی درج کی جا سکتی ہے۔"),
]


def quiz_slide(c, num, q_indices):
    header(c, num, TOTAL, "09  •  QUIZ", "کوئز — اپنی جانچ کریں", "Quiz — Test Yourself")
    y = H - 160
    for qi in q_indices:
        q, opts, _, _ = QUIZ[qi]
        draw_rtl(c, f"سوال {qi + 1}: {q}", W - 48, y, "Urdu-Bold", 19, NAVY)
        y -= 12
        for j, opt in enumerate(opts):
            letter = "ABCD"[j]
            c.setFillColor(NAVY2)
            c.circle(W - 66, y - 30, 13, stroke=0, fill=1)
            c.setFillColor(white)
            c.setFont("Helvetica-Bold", 12)
            c.drawCentredString(W - 66, y - 34, letter)
            # Latin-only options (e.g. domain names) need a Latin font:
            # Noto Naskh Arabic renders Latin as dots.
            if all(ord(ch) < 128 for ch in opt):
                c.setFont("Helvetica-Bold", 15)
                c.setFillColor(INK)
                c.drawRightString(W - 92, y - 30, opt)
            else:
                draw_rtl(c, opt, W - 92, y - 30, "Urdu", 16, INK)
            y -= 30
        y -= 20
    footer_note(c, "جوابات اگلی سلائیڈز پر ہیں — پہلے خود سوچیں، پھر جواب دیکھیں۔")


slides.append(lambda c: quiz_slide(c, 11, [0, 1]))
slides.append(lambda c: quiz_slide(c, 12, [2, 3]))
slides.append(lambda c: quiz_slide(c, 13, [4, 5]))
slides.append(lambda c: quiz_slide(c, 14, [6, 7]))
slides.append(lambda c: quiz_slide(c, 15, [8, 9]))


def answer_slide(c, num, q_indices):
    header(c, num, TOTAL, "10  •  ANSWER KEY", "جوابات اور وضاحت", "Answer Key")
    y = H - 158
    for qi in q_indices:
        q, opts, correct, why = QUIZ[qi]
        card(c, 48, y - 80, 864, 80, fill=GREEN_BG)
        draw_rtl(c, f"سوال {qi + 1}: {q}", W - 66, y - 20, "Urdu-Bold", 15, NAVY)
        # Answer line: Urdu prefix (RTL) + option (Latin drawn LTR if ASCII, else RTL)
        prefix = "درست جواب: "
        c.setFont("Urdu", 14)
        c.setFillColor(GREEN)
        c.drawRightString(W - 66, y - 40, rt(prefix))
        prefix_w = pdfmetrics.stringWidth(rt(prefix), "Urdu", 14)
        opt = opts[correct]
        if all(ord(ch) < 128 for ch in opt):
            c.setFont("Helvetica-Bold", 14)
            c.drawRightString(W - 66 - prefix_w, y - 40, opt)
        else:
            draw_rtl(c, opt, W - 66 - prefix_w, y - 40, "Urdu", 14, GREEN)
        why_lines = wrap_rtl(why, "Urdu", 12, 800)
        yy = y - 58
        for ln in why_lines[:2]:
            draw_rtl(c, ln, W - 66, yy, "Urdu", 12, GREY)
            yy -= 16
        y -= 88
    footer_note(c, "کتنے درست ہوئے؟ 8 یا زیادہ درست ہوں تو آپ فشنگ سے بچنے کے لیے تیار ہیں!")


slides.append(lambda c: answer_slide(c, 16, [0, 1, 2]))
slides.append(lambda c: answer_slide(c, 17, [3, 4, 5]))
slides.append(lambda c: answer_slide(c, 18, [6, 7, 8]))
slides.append(lambda c: answer_slide(c, 19, [9]))


def slide_closing(c):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.roundRect(28, 28, W - 56, H - 56, 14, stroke=1, fill=0)
    draw_rtl(c, "یاد رکھنے والی تین باتیں", W / 2 + 170, H - 130, "Urdu-Bold", 34, GOLD_L)
    points = [
        "رک کر سوچیں — جلدی کا دباؤ ہی چور کا ہتھیار ہے۔",
        "لنک پر کلک کرنے سے پہلے بھیجنے والا اور ایڈریس چیک کریں۔",
        "او ٹی پی اور پاس ورڈ کسی کو نہ دیں — کبھی بھی، کسی بھی حال میں۔",
    ]
    y = H - 210
    for p in points:
        c.setFillColor(GOLD)
        c.circle(W / 2 + 300, y + 7, 6, stroke=0, fill=1)
        draw_rtl(c, p, W / 2 + 282, y, "Urdu", 20, white)
        y -= 46
    c.setFillColor(GOLD)
    c.rect(W / 2 - 110, y + 8, 220, 1.5, stroke=0, fill=1)
    draw_rtl(c, "محفوظ رہیں، آگاہ رہیں — اور یہ معلومات اپنے گھر والوں سے ضرور شیئر کریں۔",
             W / 2 + 330, y - 34, "Urdu", 18, white)
    c.setFillColor(HexColor("#BFD2E4"))
    c.setFont("Helvetica", 15)
    c.drawCentredString(W / 2, 108, "Thank you  •  Questions welcome")
    c.setFont("Helvetica-Bold", 15)
    c.setFillColor(white)
    c.drawCentredString(W / 2, 80, "Arbaz Ahmed Naveed  •  CodeAlpha Cyber Security Internship")
    c.setFont("Helvetica", 12)
    c.setFillColor(HexColor("#BFD2E4"))
    c.drawCentredString(W / 2, 56, "Report phishing: FIA helpline 1991  •  NCCIA helpline 1799  •  complaint.fia.gov.pk")


slides.append(slide_closing)

# ---------------------------------------------------------------- build
assert len(slides) == TOTAL, f"slide count {len(slides)} != {TOTAL}"


def main():
    c = canvas.Canvas(OUT, pagesize=(W, H))
    c.setTitle("Phishing Awareness Training — Arbaz Ahmed Naveed (CodeAlpha)")
    c.setAuthor("Arbaz Ahmed Naveed")
    c.setSubject("Phishing Awareness Training for ordinary Pakistani users (Urdu/English)")
    for fn in slides:
        fn(c)
        c.showPage()
    c.save()
    print(f"Built {OUT} — {TOTAL} slides, {len(QUIZ)} quiz questions")


if __name__ == "__main__":
    main()
