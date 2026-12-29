Last updated: 2026-12-05

# مكتبة livereload للغة APL

مكتبة livereload للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `livereload`.

## التثبيت

```
عمار مكتبة تحميل livereload
```

أو من داخل مشروعك:

```apl
استورد livereload
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `livereload`، فلازم تكون متسطبة:

```
pip install livereload
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 47، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليفيريلود_سيرفير_سيرفير` | `livereload.server.Server` | دالة |
| `ليفيريلود_سيرفير_سيرفير_ابليكاتيون` | `livereload.server.Server.application` | دالة |
| `ليفيريلود_سيرفير_سيرفير_جلب_ويب_هاندليرس` | `livereload.server.Server.get_web_handlers` | دالة |
| `ليفيريلود_سيرفير_سيرفير_سيرف` | `livereload.server.Server.serve` | دالة |
| `ليفيريلود_سيرفير_سيرفير_ضبط_هيدير` | `livereload.server.Server.setHeader` | دالة |
| `ليفيريلود_سيرفير_سيرفير_واتش` | `livereload.server.Server.watch` | دالة |
| `ليفيريلود_سيرفير_شيل` | `livereload.server.shell` | دالة |
| `ليفيريلود_سيرفير_ضبط_هيدير` | `livereload.server.set_header` | دالة |
| `ليفيريلود_سيرفير_ليف_سكريبت_كونتينير` | `livereload.server.LiveScriptContainer` | دالة |
| `ليفيريلود_سيرفير_ليف_سكريبت_ينجيكتور` | `livereload.server.LiveScriptInjector` | دالة |
| `ليفيريلود_سيرفير_ليف_سكريبت_ينجيكتور_ترانسفورم_أول_مقطع` | `livereload.server.LiveScriptInjector.transform_first_chunk` | دالة |
| `ليفيريلود_كلي_مين` | `livereload.cli.main` | دالة |
| `ليفيريلود_هاندليرس_ستاتيك_ملف_هاندلير` | `livereload.handlers.StaticFileHandler` | دالة |
| `ليفيريلود_هاندليرس_ستاتيك_ملف_هاندلير_شاولد_ريتورن_304` | `livereload.handlers.StaticFileHandler.should_return_304` | دالة |
| `ليفيريلود_هاندليرس_فورك_ريلود_هاندلير` | `livereload.handlers.ForceReloadHandler` | دالة |
| `ليفيريلود_هاندليرس_فورك_ريلود_هاندلير_جلب` | `livereload.handlers.ForceReloadHandler.get` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_JS_هاندلير` | `livereload.handlers.LiveReloadJSHandler` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_JS_هاندلير_جلب` | `livereload.handlers.LiveReloadJSHandler.get` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير` | `livereload.handlers.LiveReloadHandler` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_الو_درافت_76` | `livereload.handlers.LiveReloadHandler.allow_draft76` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_بدء_تاسكس` | `livereload.handlers.LiveReloadHandler.start_tasks` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_بول_تاسكس` | `livereload.handlers.LiveReloadHandler.poll_tasks` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_تشيك_وريجين` | `livereload.handlers.LiveReloadHandler.check_origin` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_ريلود_ويتيرس` | `livereload.handlers.LiveReloadHandler.reload_waiters` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_سيند_ميساج` | `livereload.handlers.LiveReloadHandler.send_message` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_عند_أغلق` | `livereload.handlers.LiveReloadHandler.on_close` | دالة |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_عند_ميساج` | `livereload.handlers.LiveReloadHandler.on_message` | دالة |
| `ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير` | `livereload.handlers.MtimeStaticFileHandler` | دالة |
| `ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير_جلب_كونتينت_فيرسيون` | `livereload.handlers.MtimeStaticFileHandler.get_content_version` | دالة |
| `ليفيريلود_هاندليرس_متيم_ستاتيك_ملف_هاندلير_جلب_كونتينت_موديفيد_وقت` | `livereload.handlers.MtimeStaticFileHandler.get_content_modified_time` | دالة |
| `ليفيريلود_واتشير_I_نوتيفي_واتشير` | `livereload.watcher.INotifyWatcher` | دالة |
| `ليفيريلود_واتشير_I_نوتيفي_واتشير_بدء` | `livereload.watcher.INotifyWatcher.start` | دالة |
| `ليفيريلود_واتشير_I_نوتيفي_واتشير_واتش` | `livereload.watcher.INotifyWatcher.watch` | دالة |
| `ليفيريلود_واتشير_I_نوتيفي_واتشير_ينوتيفي_يفينت` | `livereload.watcher.INotifyWatcher.inotify_event` | دالة |
| `ليفيريلود_واتشير_جلب_واتشير_كلاس` | `livereload.watcher.get_watcher_class` | دالة |
| `ليفيريلود_واتشير_واتشير` | `livereload.watcher.Watcher` | دالة |
| `ليفيريلود_واتشير_واتشير_احذف_ديرس_فروم_يجنور` | `livereload.watcher.Watcher.remove_dirs_from_ignore` | دالة |
| `ليفيريلود_واتشير_واتشير_بدء` | `livereload.watcher.Watcher.start` | دالة |
| `ليفيريلود_واتشير_واتشير_جلب_تشانجيد_جلوب_فيليس` | `livereload.watcher.Watcher.get_changed_glob_files` | دالة |
| `ليفيريلود_واتشير_واتشير_هل_تشانجيد` | `livereload.watcher.Watcher.is_changed` | دالة |
| `ليفيريلود_واتشير_واتشير_هل_فولدير_تشانجيد` | `livereload.watcher.Watcher.is_folder_changed` | دالة |
| `ليفيريلود_واتشير_واتشير_هل_ملف_تشانجيد` | `livereload.watcher.Watcher.is_file_changed` | دالة |
| `ليفيريلود_واتشير_واتشير_هل_ملف_ريموفيد` | `livereload.watcher.Watcher.is_file_removed` | دالة |
| `ليفيريلود_واتشير_واتشير_واتش` | `livereload.watcher.Watcher.watch` | دالة |
| `ليفيريلود_واتشير_واتشير_يجنور` | `livereload.watcher.Watcher.ignore` | دالة |
| `ليفيريلود_واتشير_واتشير_يجنور_ديرس` | `livereload.watcher.Watcher.ignore_dirs` | دالة |
| `ليفيريلود_واتشير_واتشير_يكسامين` | `livereload.watcher.Watcher.examine` | دالة |
| `ليفيريلود_سيرفير_HEAD_END` | `livereload.server.HEAD_END` | ثابت |
| `ليفيريلود_سيرفير_PIPE` | `livereload.server.PIPE` | ثابت |
| `ليفيريلود_هاندليرس_ليف_ريلود_هاندلير_افتراضي_ريلود_TIME` | `livereload.handlers.LiveReloadHandler.DEFAULT_RELOAD_TIME` | ثابت |
