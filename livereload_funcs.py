"""مولّد تلقائياً — مكتبة livereload لـ APL.

مكتبة livereload للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية livereload، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIVERELOAD_FUNCS = {
    "ليفيريلود_سيرفير_سيرفير": "livereload.server.Server",
    "ليفيريلود_سيرفير_سيرفير_ابليكاتيون": "livereload.server.Server.application",
    "ليفيريلود_سيرفير_سيرفير_جلب_ويب_هاندليرس": "livereload.server.Server.get_web_handlers",
    "ليفيريلود_سيرفير_سيرفير_سيرف": "livereload.server.Server.serve",
    "ليفيريلود_سيرفير_سيرفير_ضبط_هيدير": "livereload.server.Server.setHeader",
    "ليفيريلود_سيرفير_سيرفير_واتش": "livereload.server.Server.watch",
    "ليفيريلود_سيرفير_شيل": "livereload.server.shell",
    "ليفيريلود_سيرفير_ضبط_هيدير": "livereload.server.set_header",
    "ليفيريلود_سيرفير_ليف_سكريبت_كونتينير": "livereload.server.LiveScriptContainer",
    "ليفيريلود_سيرفير_ليف_سكريبت_ينجيكتور": "livereload.server.LiveScriptInjector",
    "ليفيريلود_سيرفير_ليف_سكريبت_ينجيكتور_ترانسفورم_أول_مقطع": "livereload.server.LiveScriptInjector.transform_first_chunk",
    "ليفيريلود_كلي_مين": "livereload.cli.main",
    "ليفيريلود_هاندليرس_ستاتيك_ملف_هاندلير": "livereload.handlers.StaticFileHandler",
    "ليفيريلود_هاندليرس_ستاتيك_ملف_هاندلير_شاولد_ريتورن_304": "livereload.handlers.StaticFileHandler.should_return_304",
    "ليفيريلود_هاندليرس_فورك_ريلود_هاندلير": "livereload.handlers.ForceReloadHandler",
    "ليفيريلود_هاندليرس_فورك_ريلود_هاندلير_جلب": "livereload.handlers.ForceReloadHandler.get",
    "ليفيريلود_هاندليرس_ليف_ريلود_JS_هاندلير": "livereload.handlers.LiveReloadJSHandler",
    "ليفيريلود_هاندليرس_ليف_ريلود_JS_هاندلير_جلب": "livereload.handlers.LiveReloadJSHandler.get",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير": "livereload.handlers.LiveReloadHandler",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_الو_درافت_76": "livereload.handlers.LiveReloadHandler.allow_draft76",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_بدء_تاسكس": "livereload.handlers.LiveReloadHandler.start_tasks",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_بول_تاسكس": "livereload.handlers.LiveReloadHandler.poll_tasks",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_تشيك_وريجين": "livereload.handlers.LiveReloadHandler.check_origin",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_ريلود_ويتيرس": "livereload.handlers.LiveReloadHandler.reload_waiters",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_سيند_ميساج": "livereload.handlers.LiveReloadHandler.send_message",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_عند_أغلق": "livereload.handlers.LiveReloadHandler.on_close",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_عند_ميساج": "livereload.handlers.LiveReloadHandler.on_message",
    "ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير": "livereload.handlers.MtimeStaticFileHandler",
    "ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير_جلب_كونتينت_فيرسيون": "livereload.handlers.MtimeStaticFileHandler.get_content_version",
    "ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير_جلب_كونتينت_موديفيد_وقت": "livereload.handlers.MtimeStaticFileHandler.get_content_modified_time",
    "ليفيريلود_واتشير_I_نوتيفي_واتشير": "livereload.watcher.INotifyWatcher",
    "ليفيريلود_واتشير_I_نوتيفي_واتشير_بدء": "livereload.watcher.INotifyWatcher.start",
    "ليفيريلود_واتشير_I_نوتيفي_واتشير_واتش": "livereload.watcher.INotifyWatcher.watch",
    "ليفيريلود_واتشير_I_نوتيفي_واتشير_ينوتيفي_يفينت": "livereload.watcher.INotifyWatcher.inotify_event",
    "ليفيريلود_واتشير_جلب_واتشير_كلاس": "livereload.watcher.get_watcher_class",
    "ليفيريلود_واتشير_واتشير": "livereload.watcher.Watcher",
    "ليفيريلود_واتشير_واتشير_احذف_ديرس_فروم_يجنور": "livereload.watcher.Watcher.remove_dirs_from_ignore",
    "ليفيريلود_واتشير_واتشير_بدء": "livereload.watcher.Watcher.start",
    "ليفيريلود_واتشير_واتشير_جلب_تشانجيد_جلوب_فيليس": "livereload.watcher.Watcher.get_changed_glob_files",
    "ليفيريلود_واتشير_واتشير_هل_تشانجيد": "livereload.watcher.Watcher.is_changed",
    "ليفيريلود_واتشير_واتشير_هل_فولدير_تشانجيد": "livereload.watcher.Watcher.is_folder_changed",
    "ليفيريلود_واتشير_واتشير_هل_ملف_تشانجيد": "livereload.watcher.Watcher.is_file_changed",
    "ليفيريلود_واتشير_واتشير_هل_ملف_ريموفيد": "livereload.watcher.Watcher.is_file_removed",
    "ليفيريلود_واتشير_واتشير_واتش": "livereload.watcher.Watcher.watch",
    "ليفيريلود_واتشير_واتشير_يجنور": "livereload.watcher.Watcher.ignore",
    "ليفيريلود_واتشير_واتشير_يجنور_ديرس": "livereload.watcher.Watcher.ignore_dirs",
    "ليفيريلود_واتشير_واتشير_يكسامين": "livereload.watcher.Watcher.examine",
}

LIVERELOAD_CONSTS = {
    "ليفيريلود_سيرفير_HEAD_END": "livereload.server.HEAD_END",
    "ليفيريلود_سيرفير_PIPE": "livereload.server.PIPE",
    "ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_افتراضي_ريلود_TIME": "livereload.handlers.LiveReloadHandler.DEFAULT_RELOAD_TIME",
}

IMPORT_MODULES = ['livereload', 'livereload.cli', 'livereload.handlers', 'livereload.server', 'livereload.watcher']
IMPORT_CHECK = r"(?<![\w.])(?:livereload)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIVERELOAD_HELP = [
    "# livereload - مكتبة livereload للغة APL",
]

_LIVERELOAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _livereload_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIVERELOAD_CONSTS:
        return LIVERELOAD_CONSTS[word]
    if word in LIVERELOAD_FUNCS:
        return LIVERELOAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIVERELOAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIVERELOAD_TOKEN.sub(_livereload_replace, text)
