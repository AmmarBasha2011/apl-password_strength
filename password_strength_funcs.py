"""مولّد تلقائياً — مكتبة password_strength لـ APL.

مكتبة password_strength للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية password_strength، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PASSWORD_STRENGTH_FUNCS = {
    "باسورد_سترينجث_إحصاءات_باسورد_إحصاءات": "password_strength.stats.PasswordStats",
    "باسورد_سترينجث_إحصاءات_باسورد_إحصاءات_تيست": "password_strength.stats.PasswordStats.test",
    "باسورد_سترينجث_إحصاءات_باسورد_إحصاءات_سترينجث": "password_strength.stats.PasswordStats.strength",
    "باسورد_سترينجث_إحصاءات_باسورد_إحصاءات_عدد": "password_strength.stats.PasswordStats.count",
    "باسورد_سترينجث_إحصاءات_باسورد_إحصاءات_عدد_يكسيبت": "password_strength.stats.PasswordStats.count_except",
    "باسورد_سترينجث_إحصاءات_مخزّن_بروبيرتي": "password_strength.stats.cached_property",
    "باسورد_سترينجث_بوليسي_باسورد_بوليسي": "password_strength.policy.PasswordPolicy",
    "باسورد_سترينجث_بوليسي_باسورد_بوليسي_باسورد": "password_strength.policy.PasswordPolicy.password",
    "باسورد_سترينجث_بوليسي_باسورد_بوليسي_تيست": "password_strength.policy.PasswordPolicy.test",
    "باسورد_سترينجث_بوليسي_باسورد_بوليسي_فروم_ناميس": "password_strength.policy.PasswordPolicy.from_names",
    "باسورد_سترينجث_بوليسي_باسورد_بوليسي_كل_تيستس": "password_strength.policy.PasswordPolicy.all_tests",
    "باسورد_سترينجث_بوليسي_باوند_باسورد_إحصاءات": "password_strength.policy.BoundPasswordStats",
    "باسورد_سترينجث_بوليسي_باوند_باسورد_إحصاءات_تيست": "password_strength.policy.BoundPasswordStats.test",
    "باسورد_سترينجث_تيستس_أساس_A_تيست": "password_strength.tests_base.ATest",
    "باسورد_سترينجث_تيستس_أساس_A_تيست_اسم": "password_strength.tests_base.ATest.name",
    "باسورد_سترينجث_تيستس_أساس_A_تيست_تيست": "password_strength.tests_base.ATest.test",
    "باسورد_سترينجث_تيستس_أساس_A_تيست_ميتا": "password_strength.tests_base.ATestMeta",
}

PASSWORD_STRENGTH_CONSTS = {
}

IMPORT_MODULES = ['password_strength', 'password_strength.policy', 'password_strength.stats', 'password_strength.tests_base']
IMPORT_CHECK = r"(?<![\w.])(?:password_strength)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PASSWORD_STRENGTH_HELP = [
    "# password_strength - مكتبة password_strength للغة APL",
]

_PASSWORD_STRENGTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _password_strength_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PASSWORD_STRENGTH_CONSTS:
        return PASSWORD_STRENGTH_CONSTS[word]
    if word in PASSWORD_STRENGTH_FUNCS:
        return PASSWORD_STRENGTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PASSWORD_STRENGTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PASSWORD_STRENGTH_TOKEN.sub(_password_strength_replace, text)
