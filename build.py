# -*- coding: utf-8 -*-
"""يبني الصفحة الرئيسية + صفحات الصفوف الأربعة."""
import os
from lib import ICONS, head, header, footer, NAME, BRAND, PHONE, PHONE_INTL, FAVICON, wa

import json

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(SRC_DIR, "content")


def load_content(name):
    with open(os.path.join(CONTENT_DIR, name), encoding="utf-8") as f:
        return json.load(f)


H = load_content("home.json")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')

GRADES = [
    dict(
        slug="grade3.html", badge="٣", name="الصف الثالث الابتدائي",
        accent="#7B2338", soft="#F5E3E4", line="#E7C7CA",
        line_txt="تأسيس القراءة والكتابة، وخطوة أولى في النحو.",
        strands=["قراءة ونصوص", "نحو وقواعد", "إملاء وخط", "تعبير وتدريبات"],
        lead="صفحة الصف الثالث الابتدائي: المواعيد، ملفات الشرح والتدريبات، ولينك الحصة الأونلاين.",
        sched=[("السبت", "٤:٠٠ – ٥:٣٠ م"), ("الثلاثاء", "٤:٠٠ – ٥:٣٠ م"), ("الخميس", "٥:٠٠ – ٦:٣٠ م")],
        files=[("مذكرة شرح — الدرس الأول", "شرح مبسّط + أمثلة + تدريبات"),
               ("تدريبات القراءة والكتابة", "ورقة تدريب مع الإجابات"),
               ("مراجعة الوحدة الأولى", "ملخّص + أسئلة قصيرة"),
               ("نموذج امتحان", "على شكل ورقة الامتحان")],
        plan=[("الحصة ١", "قصة الاستماع: لعبة الكنز"),
              ("الحصة ٢", "القصة المصورة: الغابة المتحجرة"),
              ("الحصة ٣", "نشيد: الأرض"),
              ("الحصة ٤", "نص معلوماتي: ثقافات الشعوب")],
    ),
    dict(
        slug="grade4.html", badge="٤", name="الصف الرابع الابتدائي",
        accent="#1E7A76", soft="#DEEBE6", line="#BFDCD5",
        line_txt="قراءة أوسع، ونحو أوضح، وتعبير كتابي أطول.",
        strands=["قراءة ونصوص", "نحو وقواعد", "إملاء وخط", "تعبير وتدريبات"],
        lead="صفحة الصف الرابع الابتدائي: المواعيد، ملفات الشرح والتدريبات، ولينك الحصة الأونلاين.",
        sched=[("الأحد", "٤:٣٠ – ٦:٠٠ م"), ("الثلاثاء", "٤:٣٠ – ٦:٠٠ م"), ("الجمعة", "١١:٠٠ – ١٢:٣٠ م")],
        files=[("مذكرة شرح — الدرس الأول", "شرح مبسّط + أمثلة + تدريبات"),
               ("تدريبات على الجملة", "اسمية وفعلية + إعراب مبسّط"),
               ("مراجعة الوحدة الأولى", "ملخّص + أسئلة قصيرة"),
               ("نموذج امتحان", "على شكل ورقة الامتحان")],
        plan=[("الحصة ١", "نص الاستماع: الماء سر الحياة"),
              ("الحصة ٢", "نص معلوماتي: الري على مر العصور"),
              ("الحصة ٣", "شعر: بلادي اسلمي"),
              ("الحصة ٤", "قصة قصيرة: حلم ليس مستحيلًا")],
    ),
    dict(
        slug="grade5.html", badge="٥", name="الصف الخامس الابتدائي",
        accent="#A9825A", soft="#F6ECD8", line="#E7D5B4",
        line_txt="قواعد أوضح، وتدريبات أكتر على شكل الامتحان.",
        strands=["قراءة ونصوص", "نحو وقواعد", "إملاء وخط", "تعبير وتدريبات"],
        lead="صفحة الصف الخامس الابتدائي: المواعيد، ملفات الشرح والتدريبات، ولينك الحصة الأونلاين.",
        sched=[("السبت", "٦:٠٠ – ٧:٣٠ م"), ("الاثنين", "٥:٠٠ – ٦:٣٠ م"), ("الأربعاء", "٥:٠٠ – ٦:٣٠ م")],
        files=[("مذكرة شرح — الدرس الأول", "شرح مبسّط + أمثلة + تدريبات"),
               ("تدريبات على النحو", "تدريبات متدرجة مع الإجابات"),
               ("مراجعة الوحدة الأولى", "ملخّص + أسئلة قصيرة"),
               ("نموذج امتحان", "على شكل ورقة الامتحان")],
        plan=[("الحصة ١", "نص الاستماع: البورصة المصرية"),
              ("الحصة ٢", "قصة: صنع في مصر"),
              ("الحصة ٣", "نص معلوماتي: التجارة على مر الزمان"),
              ("الحصة ٤", "شعر: العلم والعمل")],
    ),
    dict(
        slug="grade6.html", badge="٦", name="الصف السادس الابتدائي",
        accent="#4A6B63", soft="#E2EAE7", line="#C6D6D2",
        line_txt="مراجعة قوية، واستعداد للانتقال للمرحلة الإعدادية.",
        strands=["قراءة ونصوص", "نحو وقواعد", "إملاء وخط", "تعبير وتدريبات"],
        lead="صفحة الصف السادس الابتدائي: المواعيد، ملفات الشرح والتدريبات، ولينك الحصة الأونلاين.",
        sched=[("الأحد", "٦:٠٠ – ٧:٣٠ م"), ("الثلاثاء", "٦:٠٠ – ٧:٣٠ م"), ("الخميس", "٦:٠٠ – ٧:٣٠ م")],
        files=[("مذكرة شرح — الدرس الأول", "شرح مبسّط + أمثلة + تدريبات"),
               ("تدريبات نحوية شاملة", "تدريبات متدرجة مع الإجابات"),
               ("مراجعة الوحدة الأولى", "ملخّص + أسئلة قصيرة"),
               ("نموذج امتحان", "على شكل ورقة الامتحان")],
        plan=[("الحصة ١", "نص الاستماع: صوتي من واحة سيوة"),
              ("الحصة ٢", "قراءة: رحلة إلى المتحف المصري الكبير"),
              ("الحصة ٣", "قراءة: أنا مصر"),
              ("الحصة ٤", "نص شعري: مصر هي الدنيا")],
    ),
]

for _g in GRADES:
    _c = load_content("grades/" + _g["slug"].replace(".html", "") + ".json")
    _g["name"] = _c["name"]
    _g["line_txt"] = _c["line_txt"]
    _g["strands"] = _c["strands"]
    _g["plan"] = [(p["session"], p["lesson"]) for p in _c["plan"]]
    _g["files"] = _c.get("files", [])


DRAFT = ("نسخة أولية للمراجعة: النصوص التعريفية والمميزات هنا مؤقتة، "
         "وهتتبدّل بعد ما نحدد اتجاه المنصة.")


def draft_bar():
    return (f'<div class="container" style="padding-top:14px">'
            f'<div class="notice" style="margin-bottom:0">{ICONS["info"]}'
            f'<span>{DRAFT}</span></div></div>')


def index():
    cards = []
    for g in GRADES:
        topics = "".join(f"<li>{s}</li>" for s in g["strands"][:3])
        cards.append(f"""      <a class="grade-card" href="{g['slug']}" style="--accent:{g['accent']};--accent-soft:{g['soft']};--accent-line:{g['line']}">
        <span class="grade-badge">{g['badge']}</span>
        <h3>{g['name']}</h3>
        <p class="grade-line">{g['line_txt']}</p>
        <ul class="grade-topics">{topics}</ul>
        <span class="grade-more">{ICONS['arrow']}صفحة الصف</span>
      </a>""")
    cards = "\n".join(cards)

    html = head(f"{BRAND} — {NAME}",
                "حصص لغة عربية أونلاين لأبناء المصريين في الخارج — المنهج المصري، الترم التاني، للصفوف من الثالث إلى السادس الابتدائي.",
                "home")
    html += header("home")
    WA_HOME = wa("السلام عليكم أستاذة ندى، عايزة أحجز لولادي حصة عربي أونلاين. ممكن أعرف المواعيد والتفاصيل؟")
    html += f"""
<main>
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-copy">
        <span class="eyebrow"><span class="dot"></span>{H['hero_eyebrow']}</span>
        <h1>{H['hero_title_1']} <span class="hl">{H['hero_title_hl']}</span><br>{H['hero_title_2']}</h1>
        <p class="hero-lead">{H['hero_lead']}</p>
        <div class="hero-meta">
          <span>{ICONS['users']}{NAME}</span>
          <span>{ICONS['phone']}<span dir="ltr">{PHONE}</span></span>
          <span>{ICONS['pin']}{H['hero_area']}</span>
        </div>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#grades">{H['hero_btn_grades']}</a>
          <a class="btn btn-ghost" href="tel:{PHONE}">{H['hero_btn_contact']}</a>
        </div>
      </div>
      <div class="plate">
        <span class="plate-kicker">{H['plate_kicker']}</span>
        <div class="plate-name">{NAME}</div>
        <p class="plate-role">{H['plate_role']}</p>
        <div class="plate-divider"></div>
        <ul class="plate-list">
          <li>{ICONS['video']}<span>{H['plate_1']}</span></li>
          <li>{ICONS['file']}<span>{H['plate_2']}</span></li>
          <li>{ICONS['target']}<span>{H['plate_3']}</span></li>
        </ul>
        <div class="plate-foot">{ICONS['phone']}<span class="num">{PHONE}</span></div>
      </div>
    </div>
  </section>

  <section class="strip" aria-label="لمحة سريعة">
    <div class="container strip-grid">
      <div class="strip-item">{ICONS['book']}<div><b>{H['strip_1_title']}</b><small>{H['strip_1_note']}</small></div></div>
      <div class="strip-item">{ICONS['video']}<div><b>{H['strip_2_title']}</b><small>{H['strip_2_note']}</small></div></div>
      <div class="strip-item">{ICONS['file']}<div><b>{H['strip_3_title']}</b><small>{H['strip_3_note']}</small></div></div>
      <div class="strip-item">{ICONS['chat']}<div><b>{H['strip_4_title']}</b><small>{H['strip_4_note']}</small></div></div>
    </div>
  </section>

  <section class="section" id="grades">
    <div class="container">
      <div class="section-head">
        <h2>{H['grades_title']}</h2>
      </div>
      <div class="grades">
{cards}
      </div>
    </div>
  </section>

  <section class="section section-alt" id="how">
    <div class="container">
      <div class="section-head">
        <span class="kicker">{H['how_kicker']}</span>
        <h2>{H['how_title']}</h2>
        <p>{H['how_sub']}</p>
      </div>
      <div class="steps">
        <div class="step">
          <span class="step-num">١</span>
          <h3>{H['step_1_title']}</h3>
          <p>{H['step_1_text']}</p>
        </div>
        <div class="step">
          <span class="step-num">٢</span>
          <h3>{H['step_2_title']}</h3>
          <p>{H['step_2_text']}</p>
        </div>
        <div class="step">
          <span class="step-num">٣</span>
          <h3>{H['step_3_title']}</h3>
          <p>{H['step_3_text']}</p>
        </div>
        <div class="step">
          <span class="step-num">٤</span>
          <h3>{H['step_4_title']}</h3>
          <p>{H['step_4_text']}</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="audience">
    <div class="container">
      <div class="section-head">
        <span class="kicker">{H['audience_kicker']}</span>
        <h2>{H['audience_title']}</h2>
        <p>{H['audience_text']}</p>
      </div>
      <div class="chips audience-chips">
        <span class="chip">{ICONS['pin']}{H['audience_place_1']}</span>
        <span class="chip">{ICONS['pin']}{H['audience_place_2']}</span>
        <span class="chip">{ICONS['pin']}{H['audience_place_3']}</span>
      </div>
    </div>
  </section>

  <section class="section" id="contact">
    <div class="container">
      <div class="contact">
        <div>
          <h2>{H['contact_title']}</h2>
          <p>{H['contact_text']}</p>
        </div>
        <div class="contact-actions">
          <a class="btn btn-light" href="tel:{PHONE}">{ICONS['phone']}<span dir="ltr">{PHONE}</span></a>
          <a class="btn btn-turq" href="{WA_HOME}" target="_blank" rel="noopener">{ICONS['chat']}{H['contact_wa']}</a>
          <span class="contact-note">{H['contact_note']}</span>
        </div>
      </div>
    </div>
  </section>
</main>
"""
    html += footer()
    return html


def grade_page(g):
    topics = "".join(f'<li><span class="n">{i+1}</span><span>{s}</span></li>'
                     for i, s in enumerate(g["strands"]))
    plan = "".join(f"<li><span class=\"wk\">{w}</span><span>{t}</span></li>" for w, t in g["plan"])
    if g["files"]:
        files = "".join(
            '<div class="file">'
            '<span class="file-ico">PDF</span>'
            '<div class="file-body">'
            f'<p class="file-name"><a href="{f["pdf"]}">{f["title"]}</a></p>'
            f'<p class="file-meta">{f.get("desc", "")}</p>'
            "</div></div>"
            for f in g["files"]
        )
    else:
        files = ('<div class="file file-empty"><span class="file-ico">PDF</span>'
                 '<div class="file-body">'
                 '<p class="file-name">الملفات هتتضاف قريبًا <span class="tag">قريبًا</span></p>'
                 '<p class="file-meta">أول ملف شرح هيظهر هنا بعد أول حصة، وبيتبعت على واتساب في نفس الوقت.</p>'
                 "</div></div>")
    lead = (f"صفحة {g['name']}: المواعيد، ملفات الشرح والتدريبات على المنهج المصري — الترم التاني، "
            "ولينك الحصة الأونلاين.")

    html = head(f"{g['name']} — {BRAND}",
                f"صفحة {g['name']} على المنهج المصري — الترم التاني: المواعيد، ملفات الشرح والتدريبات، ولينك الحصة.",
                "grade")
    html += header("grades")
    WA_GRADE = wa("السلام عليكم أستاذة ندى، عايزة أحجز لولادي في " + g['name'] + ". ممكن أعرف المواعيد والتفاصيل؟")
    html += f"""
<main>
  <section class="page-hero" style="--accent:{g['accent']}">
    <div class="container">
      <nav class="crumbs" aria-label="مسار الصفحة">
        <a href="index.html">الرئيسية</a><span class="sep">/</span>
        <a href="index.html#grades">الصفوف</a><span class="sep">/</span>
        <span>{g['name']}</span>
      </nav>
      <h1>{g['name']}</h1>
      <p class="lead">{lead}</p>
      <div class="chips">
        <span class="chip">{ICONS['book']}المنهج المصري — ترم تاني</span>
        <span class="chip">{ICONS['video']}حصص أونلاين</span>
        <span class="chip">{ICONS['users']}مجموعات صغيرة</span>
        <span class="chip">{ICONS['file']}مذكرة لكل درس</span>
      </div>
    </div>
  </section>

  <section class="section tight">
    <div class="container layout">
      <div>
        <p class="grade-intro">المنهج المصري — الترم التاني. الملفات بتترفع هنا بعد كل حصة، ولينك الحصة بيتفتح قبلها بعشر دقايق.</p>

        <div class="panel">
          <div class="panel-head"><h2>المواعيد</h2></div>
          <div class="open-schedule">
            <p class="open-schedule-text">المواعيد على الخاص</p>
            <a class="btn btn-turq" href="{WA_GRADE}" target="_blank" rel="noopener">{ICONS['chat']}تواصل</a>
          </div>
        </div>

        <div class="panel">
          <div class="panel-head"><h2>ملفات الشرح والتدريبات</h2><span class="hint">PDF جاهز للطبع</span></div>
{files}
        </div>

        <div class="panel">
          <div class="panel-head"><h2>خطة الحصص</h2></div>
          <p class="plan-sub">٢–٣ حصص في الأسبوع حسب مستوى الطالب</p>
          <ul class="plan">{plan}</ul>
        </div>
      </div>

      <aside>
        <div class="panel aside">
          <div class="panel-head"><h2>بطاقة الصف</h2></div>
          <ul class="facts">
            <li><span class="k">المادة</span><span class="v">اللغة العربية</span></li>
            <li><span class="k">الصف</span><span class="v">{g['name'].replace('الصف ', '')}</span></li>
            <li><span class="k">المنهج</span><span class="v">المصري — ترم تاني</span></li>
            <li><span class="k">نظام الحصة</span><span class="v">أونلاين</span></li>
            <li><span class="k">مدة الحصة</span><span class="v">٤٠ دقيقة</span></li>
            <li><span class="k">المجموعة</span><span class="v">صغيرة</span></li>
          </ul>
          <div class="side-cta">
            <a class="btn btn-primary" href="tel:{PHONE}">احجز مكان</a>
            <a class="btn btn-ghost" href="{WA_GRADE}" target="_blank" rel="noopener">اسأل على واتساب</a>
          </div>
        </div>

        <div class="panel">
          <div class="panel-head"><h2>لينك الحصة</h2></div>
          <p class="file-meta" style="margin-bottom:12px">اللينك بيتفتح قبل الحصة بعشر دقايق.</p>
          <a class="btn btn-quiet" href="#" aria-disabled="true" onclick="return false" style="width:100%">يُضاف قبل الحصة</a>
        </div>

        <div class="panel">
          <div class="panel-head"><h2>محاور المنهج</h2></div>
          <ul class="topics">{topics}</ul>
        </div>
      </aside>
    </div>
  </section>
</main>
"""
    html += footer()
    return html


def main():
    import shutil
    os.makedirs(OUT, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in ("assets", "admin", "files"):
        src_dir = os.path.join(here, folder)
        dst_dir = os.path.join(OUT, folder)
        if os.path.isdir(src_dir):
            shutil.rmtree(dst_dir, ignore_errors=True)
            shutil.copytree(src_dir, dst_dir)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index())
    for g in GRADES:
        with open(os.path.join(OUT, g["slug"]), "w", encoding="utf-8") as f:
            f.write(grade_page(g))
    with open(os.path.join(OUT, "assets/img/favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    print("built:", ", ".join(["index.html"] + [g["slug"] for g in GRADES]))


if __name__ == "__main__":
    main()
