# -*- coding: utf-8 -*-
"""قوالب مشتركة لموقع سلسلة التفوق — الهيدر والفوتر والأيقونات."""

PHONE = "01558402308"
PHONE_INTL = "201558402308"

from urllib.parse import quote

def wa(text):
    """رابط واتساب برسالة جاهزة."""
    return "https://wa.me/%s?text=%s" % (PHONE_INTL, quote(text, safe=""))

NAME = "أ/ ندى سلامه"
BRAND = "سلسلة التفوق في اللغة العربية"
BRAND_SHORT = "سلسلة التفوق"

ICONS = {
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15.5H6.5A2.5 2.5 0 0 0 4 21z"/><path d="M4 18.5A2.5 2.5 0 0 1 6.5 16H19"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6.5 9.5 17 4 11.6"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8.5 3.5v3M15.5 3.5v3"/></svg>',
    "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="6" width="13" height="12" rx="2.5"/><path d="M15.5 10.5 21 7.5v9l-5.5-3z"/></svg>',
    "file": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3.5H7.5A2 2 0 0 0 5.5 5.5v13a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2V8z"/><path d="M14 3.5V8h4.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7 2 2 0 0 1 6.5 3.5z"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 12.2c0 4-3.8 7.2-8.5 7.2a10 10 0 0 1-2.9-.4L4 20.5l1.3-3.4A6.9 6.9 0 0 1 3.5 12.2c0-4 3.8-7.2 8.5-7.2s8.5 3.2 8.5 7.2z"/></svg>',
    "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.2"/><path d="M3.5 20c0-3 2.5-5.2 5.5-5.2s5.5 2.2 5.5 5.2"/><path d="M16 5.2a3.2 3.2 0 0 1 0 5.9M17.5 14.6c2 .6 3.3 2.4 3.3 4.6"/></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 6l-6 6 6 6"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.7"/><path d="M12 11v5.5M12 7.8v.4"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s6.5-6 6.5-11a6.5 6.5 0 1 0-13 0C5.5 15 12 21 12 21z"/><circle cx="12" cy="10" r="2.4"/></svg>',
}

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="14" fill="#7B2338"/>'
           '<path d="M14 18a5 5 0 0 1 5-5h26v30H19a5 5 0 0 0-5 5z" fill="none" stroke="#FDF7EC" stroke-width="3.2" stroke-linejoin="round"/>'
           '<path d="M14 43a5 5 0 0 1 5-5h26" fill="none" stroke="#BE9A5C" stroke-width="3.2" stroke-linecap="round"/></svg>')


def head(title, description, page):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#FBF6EC">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body data-page="{page}">
"""


def header(active=""):
    def cls(key):
        return ' class="is-active"' if key == active else ""
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="{BRAND}">
      <span class="brand-mark">{ICONS['book']}</span>
      <span class="brand-text">
        <span class="brand-name">{BRAND_SHORT}</span>
        <span class="brand-sub">في اللغة العربية</span>
      </span>
    </a>
    <nav class="nav" aria-label="التنقل الرئيسي">
      <a href="index.html"{cls('home')}>الرئيسية</a>
      <a href="index.html#grades"{cls('grades')}>الصفوف</a>
      <a href="index.html#how"{cls('how')}>طريقة العمل</a>
      <a href="index.html#contact"{cls('contact')}>التواصل</a>
    </nav>
    <div class="header-cta">
      <a class="btn btn-primary" href="tel:{PHONE}">احجز مكان</a>
    </div>
  </div>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="container footer-inner">
    <div class="footer-brand">
      <b>{BRAND}</b>
      <span>{NAME}</span>
    </div>
    <div class="footer-note">
      <span>{ICONS['phone']}<span dir="ltr">{PHONE}</span></span>
      <span>{ICONS['book']}المنهج المصري</span>
      <span>{ICONS['video']}حصص أونلاين</span>
      <span>{ICONS['users']}مجموعات صغيرة</span>
    </div>
  </div>
</footer>
</body>
</html>
"""
