# AI assistance: Claude (Anthropic) helped review this file and fix specific bugs.

from datetime import date, datetime, timedelta
from urllib.parse import urlparse

from cs50 import SQL
from dateutil.relativedelta import relativedelta
from flask import Flask, redirect, render_template, request, session, url_for
from hijridate import Gregorian

from translations import (
    HIJRI_MONTHS,
    MILESTONE_NAMES,
    MONTHS,
    TEXT,
    UNITS_AR,
    WEEKDAYS,
    ZODIAC_NAMES,
)

app = Flask(__name__)
app.secret_key = "birthday-app-dev-key"
db = SQL("sqlite:///events.db")

LANGS = ("ar", "en")

# بداية كل برج (شهر، يوم). من 1 إلى 19 يناير هو الجدي، وهو آخر اسم في القائمة.
ZODIAC_STARTS = [
    (1, 20), (2, 19), (3, 21), (4, 20), (5, 21), (6, 21),
    (7, 23), (8, 23), (9, 23), (10, 23), (11, 22), (12, 22),
]

# المحطات بالأيام (محطات الثواني تحوّلت إلى أيام كاملة)
MILESTONES = [
    ("d1000", 1000),
    ("d5000", 5000),
    ("d10000", 10000),
    ("d15000", 15000),
    ("d20000", 20000),
    ("d25000", 25000),
    ("d30000", 30000),
    ("s500m", 500_000_000 // 86400),
    ("s1b", 1_000_000_000 // 86400),
    ("s1_5b", 1_500_000_000 // 86400),
    ("s2b", 2_000_000_000 // 86400),
]


# ---------- اللغة ----------
def current_lang():
    """لغة المستخدم المحفوظة (العربية افتراضياً)."""
    lang = session.get("lang", "ar")
    return lang if lang in LANGS else "ar"


def tr(key, **values):
    """نص واجهة بلغة المستخدم، مع تعويض المتغيرات {name} إن وُجدت."""
    return TEXT[current_lang()][key].format(**values)


@app.context_processor
def inject_language():
    """متغيرات متاحة في كل القوالب."""
    lang = current_lang()
    return {
        "lang": lang,
        "direction": "rtl" if lang == "ar" else "ltr",
        "other_lang": "en" if lang == "ar" else "ar",
        "t": tr,
        "months": MONTHS[lang],
    }


def count_text(n, unit):
    """عدد مع معدوده بصيغة صحيحة: سنة، سنتين، 3 سنوات، 11 سنة / 1 year، 5 years."""
    if current_lang() == "en":
        return f"{n:,} {unit}{'' if n == 1 else 's'}"
    forms = UNITS_AR[unit]
    if n == 1:
        return forms["one"]
    if n == 2:
        return forms["two"]
    if 3 <= n <= 10:
        return f"{n:,} {forms['few']}"
    return f"{n:,} {forms['many']}"


def age_text(n):
    """عمر للجمل: بالعربية مع المعدود، وبالإنجليزية رقم فقط (when you turn 15)."""
    return str(n) if current_lang() == "en" else count_text(n, "year")


def duration_text(years, months, days):
    """مدة بالسنوات والأشهر والأيام مع حذف الأجزاء الصفرية."""
    parts = []
    if years:
        parts.append(count_text(years, "year"))
    if months:
        parts.append(count_text(months, "month"))
    if days:
        parts.append(count_text(days, "day"))

    if current_lang() == "en":
        if not parts:
            return "less than a day"
        if len(parts) == 1:
            return parts[0]
        return ", ".join(parts[:-1]) + " and " + parts[-1]
    return " و".join(parts) or "أقل من يوم"


def year_text(year):
    """سنة حدث: 1972م / 106 ق.م بالعربية، و1972 / 106 BC بالإنجليزية."""
    if current_lang() == "en":
        return f"{-year} BC" if year < 0 else str(year)
    return f"{-year} ق.م" if year < 0 else f"{year}م"


# ---------- الحسابات ----------
def render_form(error=None, status=200):
    """عرض صفحة الإدخال مع رسالة خطأ اختيارية."""
    return render_template("index.html", error=error), status


def parse_birthdate(day, month, year):
    """تحويل اليوم والشهر والسنة إلى تاريخ، وإرجاع None إذا كان غير صالح."""
    try:
        birth = date(int(year), int(month), int(day))
    except (ValueError, TypeError):
        return None
    return birth if birth.year >= 1900 else None


def random_item(birth, kind):
    """ميلاد أو حدث عشوائي من يوم الميلاد نفسه، مع تفادي ما عُرض آخر مرة."""
    # اسم العمود يُختار من قيمتين ثابتتين (ليس من مدخلات المستخدم) فهو آمن
    column = "text_ar" if current_lang() == "ar" else "text_en"
    base = (
        f"SELECT id, year, {column} AS text FROM events "
        "WHERE month = ? AND day = ? AND type = ? "
    )
    rows = db.execute(
        base + "AND id != ? ORDER BY RANDOM() LIMIT 1",
        birth.month, birth.day, kind, session.get(kind, 0),
    )
    if not rows:  # لا يوجد إلا العنصر السابق نفسه
        rows = db.execute(
            base + "ORDER BY RANDOM() LIMIT 1",
            birth.month, birth.day, kind,
        )
    if not rows:
        return None

    session[kind] = rows[0]["id"]
    return {"text": rows[0]["text"], "year_text": year_text(rows[0]["year"])}


def calculate_age_stats(birth, now):
    """حساب جميع إحصائيات العمر."""
    today = now.date()
    age = relativedelta(today, birth)
    total_days = (today - birth).days

    elapsed = now - datetime.combine(birth, datetime.min.time())
    total_seconds = int(elapsed.total_seconds())

    return {
        "duration": duration_text(age.years, age.months, age.days),
        "total_months": age.years * 12 + age.months,
        "total_weeks": total_days // 7,
        "total_days": total_days,
        "total_hours": total_seconds // 3600,
        "total_minutes": total_seconds // 60,
        "total_seconds": total_seconds,
        "weekday": WEEKDAYS[current_lang()][birth.weekday()],
    }


def zodiac_sign(birth):
    """اسم برج المولود (للتسلية)."""
    index = len(ZODIAC_STARTS) - 1  # الجدي: من 1 إلى 19 يناير
    for i, start in enumerate(ZODIAC_STARTS):
        if (birth.month, birth.day) >= start:
            index = i
    return ZODIAC_NAMES[current_lang()][index]


def next_birthday(birth, today):
    """أقرب عيد ميلاد قادم (أو اليوم نفسه). وموعد 29 فبراير يصير 1 مارس في السنوات غير الكبيسة."""
    year = today.year
    while True:
        try:
            upcoming = date(year, birth.month, birth.day)
        except ValueError:
            upcoming = date(year, 3, 1)
        if upcoming >= today:
            return upcoming
        year += 1


def birthday_info(birth, today):
    """البرج وجملة عيد الميلاد القادم."""
    upcoming = next_birthday(birth, today)
    left = relativedelta(upcoming, today)
    days_left = (upcoming - today).days
    age = age_text(upcoming.year - birth.year)

    if days_left == 0:
        text = tr("birthday_today", age=age)
    else:
        extra = ""
        if left.months:
            extra = tr("extra_total", total=count_text(days_left, "day"))
        text = tr(
            "birthday_soon",
            left=duration_text(0, left.months, left.days),
            extra=extra,
            weekday=WEEKDAYS[current_lang()][upcoming.weekday()],
            age=age,
        )
    return {"zodiac": zodiac_sign(birth), "birthday_text": text}


def hijri_info(birth, today):
    """تاريخ الميلاد الهجري والعمر بالسنوات الهجرية (تقويم أم القرى)."""
    try:
        born = Gregorian(birth.year, birth.month, birth.day).to_hijri()
        now = Gregorian(today.year, today.month, today.day).to_hijri()
    except (ValueError, OverflowError):
        return None  # تاريخ خارج النطاق الذي تدعمه المكتبة

    lang = current_lang()
    passed = (now.month, now.day) >= (born.month, born.day)
    suffix = "هـ" if lang == "ar" else " AH"
    return {
        "birth": f"{born.day} {HIJRI_MONTHS[lang][born.month - 1]} {born.year}{suffix}",
        "age": count_text(now.year - born.year - (0 if passed else 1), "year"),
    }


def milestone_sentence(milestone, birth, today, past):
    """جملة جاهزة العرض عن محطة (ماضية أو قادمة)."""
    key, days = milestone
    lang = current_lang()
    when = birth + timedelta(days=days)
    gap = abs((when - today).days)

    if not past:
        timing = tr("when_in", n=count_text(gap, "day"))
    elif gap == 0:
        timing = tr("when_today")
    else:
        timing = tr("when_ago", n=count_text(gap, "day"))

    return tr(
        "last_milestone" if past else "next_milestone",
        label=MILESTONE_NAMES[lang][key],
        weekday=WEEKDAYS[lang][when.weekday()],
        date=f"{when.day} {MONTHS[lang][when.month - 1]} {when.year}",
        timing=timing,
    )


def milestones_info(birth, today):
    """آخر محطة مضت وأقرب محطة قادمة."""
    total_days = (today - birth).days
    items = sorted(MILESTONES, key=lambda m: m[1])
    passed = [m for m in items if m[1] <= total_days]
    future = [m for m in items if m[1] > total_days]
    return {
        "last_milestone": milestone_sentence(passed[-1], birth, today, True) if passed else None,
        "next_milestone": milestone_sentence(future[0], birth, today, False) if future else None,
    }


# ---------- الصفحات ----------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_form()

    birth = parse_birthdate(
        request.form.get("day"), request.form.get("month"), request.form.get("year")
    )
    if birth is None:
        return render_form(tr("invalid_date"), 400)

    now = datetime.now()
    if birth > now.date():
        return render_form(tr("future_date"), 400)

    return render_template(
        "result.html",
        **calculate_age_stats(birth, now),
        **birthday_info(birth, now.date()),
        **milestones_info(birth, now.date()),
        hijri=hijri_info(birth, now.date()),
        person=random_item(birth, "birth"),
        happening=random_item(birth, "event"),
    )


@app.route("/compare", methods=["GET", "POST"])
def compare():
    if request.method == "GET":
        return render_template("compare.html")

    today = date.today()
    defaults = {"1": tr("first_person"), "2": tr("second_person")}
    people = []
    for i in ("1", "2"):
        birth = parse_birthdate(
            request.form.get("day" + i),
            request.form.get("month" + i),
            request.form.get("year" + i),
        )
        if birth is None or birth > today:
            return render_template("compare.html", error=tr("invalid_date")), 400
        name = request.form.get("name" + i, "").strip()[:30] or defaults[i]
        people.append({"name": name, "birth": birth, "age": relativedelta(today, birth).years})

    older, younger = sorted(people, key=lambda p: p["birth"])
    gap = relativedelta(younger["birth"], older["birth"])
    total_days = (younger["birth"] - older["birth"]).days

    if total_days == 0:
        summary = tr("same_day", a=older["name"], b=younger["name"])
    else:
        extra = ""
        if gap.years or gap.months:
            extra = tr("extra_total", total=count_text(total_days, "day"))
        summary = tr(
            "older_than",
            older=older["name"],
            younger=younger["name"],
            gap=duration_text(gap.years, gap.months, gap.days),
            extra=extra,
        )

    ages = tr(
        "ages_line",
        a=older["name"], age_a=count_text(older["age"], "year"),
        b=younger["name"], age_b=count_text(younger["age"], "year"),
    )
    return render_template("compare.html", summary=summary, ages=ages)


@app.route("/lang/<code>")
def set_language(code):
    """حفظ اللغة المختارة ثم العودة إلى الصفحة السابقة."""
    if code in LANGS:
        session["lang"] = code
    ref = request.referrer
    if ref and urlparse(ref).netloc == request.host:
        return redirect(ref)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
