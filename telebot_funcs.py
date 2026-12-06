"""مولّد تلقائياً — مكتبة telebot لـ APL.

مكتبة telebot_router للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية telebot_router، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TELEBOT_FUNCS = {
    "تيليبوت_راوتير_تيل_بوت": "telebot_router.TeleBot",
    "تيليبوت_راوتير_تيل_بوت_أضف_حدّث_رول": "telebot_router.TeleBot.add_update_rule",
    "تيليبوت_راوتير_تيل_بوت_بروسيس_حدّث": "telebot_router.TeleBot.process_update",
    "تيليبوت_راوتير_تيل_بوت_بروسيس_وبداتيس": "telebot_router.TeleBot.process_updates",
    "تيليبوت_راوتير_تيل_بوت_بول": "telebot_router.TeleBot.poll",
    "تيليبوت_راوتير_تيل_بوت_جلب_مي": "telebot_router.TeleBot.get_me",
    "تيليبوت_راوتير_تيل_بوت_جلب_وبداتيس": "telebot_router.TeleBot.get_updates",
    "تيليبوت_راوتير_تيل_بوت_جلب_وسير_بروفيل_فوتوس": "telebot_router.TeleBot.get_user_profile_photos",
    "تيليبوت_راوتير_تيل_بوت_راوت": "telebot_router.TeleBot.route",
    "تيليبوت_راوتير_تيل_بوت_سيند_اوديو": "telebot_router.TeleBot.send_audio",
    "تيليبوت_راوتير_تيل_بوت_سيند_تشات_اكتيون": "telebot_router.TeleBot.send_chat_action",
    "تيليبوت_راوتير_تيل_بوت_سيند_دوكومينت": "telebot_router.TeleBot.send_document",
    "تيليبوت_راوتير_تيل_بوت_سيند_ستيكير": "telebot_router.TeleBot.send_sticker",
    "تيليبوت_راوتير_تيل_بوت_سيند_فوتو": "telebot_router.TeleBot.send_photo",
    "تيليبوت_راوتير_تيل_بوت_سيند_فيديو": "telebot_router.TeleBot.send_video",
    "تيليبوت_راوتير_تيل_بوت_سيند_لوكاتيون": "telebot_router.TeleBot.send_location",
    "تيليبوت_راوتير_تيل_بوت_سيند_ميساج": "telebot_router.TeleBot.send_message",
    "تيليبوت_راوتير_تيل_بوت_ضبط_ويبهوك": "telebot_router.TeleBot.set_webhook",
    "تيليبوت_راوتير_تيل_بوت_فوروارد_ميساج": "telebot_router.TeleBot.forward_message",
    "تيليبوت_راوتير_تيل_بوت_ليستين": "telebot_router.TeleBot.listen",
}

TELEBOT_CONSTS = {
}

IMPORT_MODULES = ['telebot_router']
IMPORT_CHECK = r"(?<![\w.])(?:telebot_router)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TELEBOT_HELP = [
    "# telebot - مكتبة telebot_router للغة APL",
]

_TELEBOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _telebot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TELEBOT_CONSTS:
        return TELEBOT_CONSTS[word]
    if word in TELEBOT_FUNCS:
        return TELEBOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TELEBOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TELEBOT_TOKEN.sub(_telebot_replace, text)
