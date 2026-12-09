# AI assistance: Claude (Anthropic) helped review this file and fix specific bugs.

"""كل النصوص التي يراها المستخدم، بالعربية والإنجليزية."""

TEXT = {
    "ar": {
        # عام
        "app_title": "حاسبة العمر",
        "home_heading": "احسب عمرك",
        "day": "اليوم",
        "month": "الشهر",
        "year": "السنة",
        "calculate": "احسب",
        "compare_link": "قارن عمرك بعمر شخص آخر",
        "invalid_date": "التاريخ غير صالح",
        "future_date": "تاريخ الميلاد في المستقبل",
        "switch_language": "English",
        "dark_mode": "الوضع الداكن",
        "light_mode": "الوضع العادي",
        # صفحة النتيجة
        "result_title": "نتيجتك",
        "your_age": "عمرك",
        "in_months": "بالأشهر",
        "in_weeks": "بالأسابيع",
        "in_days": "بالأيام",
        "in_hours": "بالساعات",
        "in_minutes": "بالدقائق",
        "in_seconds": "بالثواني",
        "born_on": "وُلدت في يوم",
        "zodiac_label": "برجك",
        "hijri_summary": "التاريخ الهجري",
        "hijri_born": "ولدت في",
        "hijri_age": "عمرك بالهجري",
        "hijri_note": "حسب تقويم أم القرى، وقد يختلف يوماً عن رؤية الهلال.",
        "next_birthday_heading": "عيد ميلادك القادم",
        "birthday_today": "عيد ميلادك اليوم! 🎉 كل عام وأنت بخير، تبلغ {age}.",
        "birthday_soon": "بعد {left}{extra}، يصادف يوم {weekday}، وتبلغ {age}.",
        "extra_total": " (أي {total})",
        "milestones_heading": "محطات العمر",
        "last_milestone": "آخر محطة: {label}، كانت يوم {weekday} {date} ({timing}).",
        "next_milestone": "المحطة القادمة: {label}، يوم {weekday} {date} ({timing}).",
        "when_today": "اليوم! 🎉",
        "when_ago": "قبل {n}",
        "when_in": "بعد {n}",
        "person_heading": "وُلد في مثل يومك",
        "event_heading": "حدث في مثل يومك",
        "new_calc": "حساب جديد",
        # صفحة المقارنة
        "compare_title": "قارن عمرين",
        "compare_result": "النتيجة",
        "first_person": "الشخص الأول",
        "second_person": "الشخص الثاني",
        "name_optional": "الاسم (اختياري)",
        "compare_button": "قارن",
        "back_home": "العودة إلى حاسبة العمر",
        "same_day": "{a} و{b} وُلدا في اليوم نفسه! 🎉",
        "older_than": "{older} أكبر من {younger} بفارق {gap}{extra}.",
        "ages_line": "عمر {a}: {age_a}، وعمر {b}: {age_b}.",
    },
    "en": {
        # General
        "app_title": "Age Calculator",
        "home_heading": "Calculate your age",
        "day": "Day",
        "month": "Month",
        "year": "Year",
        "calculate": "Calculate",
        "compare_link": "Compare your age with someone else's",
        "invalid_date": "Invalid date",
        "future_date": "Birth date is in the future",
        "switch_language": "العربية",
        "dark_mode": "Dark Mode",
        "light_mode": "Light Mode",
        # Result page
        "result_title": "Your result",
        "your_age": "Your age",
        "in_months": "In months",
        "in_weeks": "In weeks",
        "in_days": "In days",
        "in_hours": "In hours",
        "in_minutes": "In minutes",
        "in_seconds": "In seconds",
        "born_on": "You were born on a",
        "zodiac_label": "Your zodiac sign",
        "hijri_summary": "Hijri date",
        "hijri_born": "Born on",
        "hijri_age": "Hijri age",
        "hijri_note": "Based on the Umm al-Qura calendar; it may differ by a day from moon sighting.",
        "next_birthday_heading": "Your next birthday",
        "birthday_today": "Happy birthday! 🎉 You turn {age} today.",
        "birthday_soon": "In {left}{extra}, on a {weekday}, when you turn {age}.",
        "extra_total": " (that's {total})",
        "milestones_heading": "Life milestones",
        "last_milestone": "Last milestone: {label}, on {weekday} {date} ({timing}).",
        "next_milestone": "Next milestone: {label}, on {weekday} {date} ({timing}).",
        "when_today": "today! 🎉",
        "when_ago": "{n} ago",
        "when_in": "in {n}",
        "person_heading": "Born on your day",
        "event_heading": "Happened on your day",
        "new_calc": "New calculation",
        # Compare page
        "compare_title": "Compare two ages",
        "compare_result": "Result",
        "first_person": "First person",
        "second_person": "Second person",
        "name_optional": "Name (optional)",
        "compare_button": "Compare",
        "back_home": "Back to the age calculator",
        "same_day": "{a} and {b} were born on the same day! 🎉",
        "older_than": "{older} is older than {younger} by {gap}{extra}.",
        "ages_line": "{a} is {age_a} old, and {b} is {age_b} old.",
    },
}

MONTHS = {
    "ar": [
        "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
        "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
    ],
    "en": [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ],
}

WEEKDAYS = {
    "ar": ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"],
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
}

HIJRI_MONTHS = {
    "ar": [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
        "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
    ],
    "en": [
        "Muharram", "Safar", "Rabi' al-awwal", "Rabi' al-thani",
        "Jumada al-awwal", "Jumada al-thani", "Rajab", "Sha'ban",
        "Ramadan", "Shawwal", "Dhu al-Qi'dah", "Dhu al-Hijjah",
    ],
}

# بنفس ترتيب ZODIAC_STARTS في app.py (الدلو أولاً والجدي أخيراً)
ZODIAC_NAMES = {
    "ar": [
        "الدلو", "الحوت", "الحمل", "الثور", "الجوزاء", "السرطان",
        "الأسد", "العذراء", "الميزان", "العقرب", "القوس", "الجدي",
    ],
    "en": [
        "Aquarius", "Pisces", "Aries", "Taurus", "Gemini", "Cancer",
        "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn",
    ],
}

MILESTONE_NAMES = {
    "ar": {
        "d1000": "1,000 يوم",
        "d5000": "5,000 يوم",
        "d10000": "10,000 يوم",
        "d15000": "15,000 يوم",
        "d20000": "20,000 يوم",
        "d25000": "25,000 يوم",
        "d30000": "30,000 يوم",
        "s500m": "500 مليون ثانية",
        "s1b": "مليار ثانية",
        "s1_5b": "مليار ونصف ثانية",
        "s2b": "ملياران ثانية",
    },
    "en": {
        "d1000": "1,000 days",
        "d5000": "5,000 days",
        "d10000": "10,000 days",
        "d15000": "15,000 days",
        "d20000": "20,000 days",
        "d25000": "25,000 days",
        "d30000": "30,000 days",
        "s500m": "500 million seconds",
        "s1b": "1 billion seconds",
        "s1_5b": "1.5 billion seconds",
        "s2b": "2 billion seconds",
    },
}

# صيغ المعدود العربي: واحد، اثنان، من 3 إلى 10، من 11 فما فوق
UNITS_AR = {
    "year": {"one": "سنة", "two": "سنتين", "few": "سنوات", "many": "سنة"},
    "month": {"one": "شهر", "two": "شهرين", "few": "أشهر", "many": "شهراً"},
    "day": {"one": "يوم", "two": "يومين", "few": "أيام", "many": "يوماً"},
}
