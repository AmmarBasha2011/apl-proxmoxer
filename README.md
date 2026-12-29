Last updated: 2026-12-05

# مكتبة proxmoxer للغة APL

مكتبة proxmoxer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `proxmoxer`.

## التثبيت

```
عمار مكتبة تحميل proxmoxer
```

أو من داخل مشروعك:

```apl
استورد proxmoxer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `proxmoxer`، فلازم تكون متسطبة:

```
pip install proxmoxer
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 62، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروكسموكسير_باكيندس_سش_باراميكو_باكيند` | `proxmoxer.backends.ssh_paramiko.Backend` | دالة |
| `بروكسموكسير_باكيندس_سش_باراميكو_سش_باراميكو_سيسيون` | `proxmoxer.backends.ssh_paramiko.SshParamikoSession` | دالة |
| `بروكسموكسير_باكيندس_سش_باراميكو_سش_باراميكو_سيسيون_وبلود_ملف_وبج` | `proxmoxer.backends.ssh_paramiko.SshParamikoSession.upload_file_obj` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير` | `proxmoxer.backends.command_base.JsonSimpleSerializer` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير_لودس` | `proxmoxer.backends.command_base.JsonSimpleSerializer.loads` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير_لودس_يرورس` | `proxmoxer.backends.command_base.JsonSimpleSerializer.loads_errors` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_ريسبونس` | `proxmoxer.backends.command_base.Response` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_شيل_اربط` | `proxmoxer.backends.command_base.shell_join` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند` | `proxmoxer.backends.command_base.CommandBaseBackend` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_أساس_ورل` | `proxmoxer.backends.command_base.CommandBaseBackend.get_base_url` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_سيرياليزير` | `proxmoxer.backends.command_base.CommandBaseBackend.get_serializer` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_سيسيون` | `proxmoxer.backends.command_base.CommandBaseBackend.get_session` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون` | `proxmoxer.backends.command_base.CommandBaseSession` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون_ريكويست` | `proxmoxer.backends.command_base.CommandBaseSession.request` | دالة |
| `بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون_وبلود_ملف_وبج` | `proxmoxer.backends.command_base.CommandBaseSession.upload_file_obj` | دالة |
| `بروكسموكسير_باكيندس_لوكال_باكيند` | `proxmoxer.backends.local.Backend` | دالة |
| `بروكسموكسير_باكيندس_لوكال_لوكال_سيسيون` | `proxmoxer.backends.local.LocalSession` | دالة |
| `بروكسموكسير_باكيندس_لوكال_لوكال_سيسيون_وبلود_ملف_وبج` | `proxmoxer.backends.local.LocalSession.upload_file_obj` | دالة |
| `بروكسموكسير_باكيندس_هتبس_باكيند` | `proxmoxer.backends.https.Backend` | دالة |
| `بروكسموكسير_باكيندس_هتبس_باكيند_جلب_أساس_ورل` | `proxmoxer.backends.https.Backend.get_base_url` | دالة |
| `بروكسموكسير_باكيندس_هتبس_باكيند_جلب_توكينس` | `proxmoxer.backends.https.Backend.get_tokens` | دالة |
| `بروكسموكسير_باكيندس_هتبس_باكيند_جلب_سيرياليزير` | `proxmoxer.backends.https.Backend.get_serializer` | دالة |
| `بروكسموكسير_باكيندس_هتبس_باكيند_جلب_سيسيون` | `proxmoxer.backends.https.Backend.get_session` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_ابي_توكين_اوث` | `proxmoxer.backends.https.ProxmoxHTTPApiTokenAuth` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث` | `proxmoxer.backends.https.ProxmoxHTTPAuth` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس` | `proxmoxer.backends.https.ProxmoxHTTPAuthBase` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس_جلب_توكينس` | `proxmoxer.backends.https.ProxmoxHTTPAuthBase.get_tokens` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس_جلب_كوكيس` | `proxmoxer.backends.https.ProxmoxHTTPAuthBase.get_cookies` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_جلب_توكينس` | `proxmoxer.backends.https.ProxmoxHTTPAuth.get_tokens` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_جلب_كوكيس` | `proxmoxer.backends.https.ProxmoxHTTPAuth.get_cookies` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_هتب_سيسيون` | `proxmoxer.backends.https.ProxmoxHttpSession` | دالة |
| `بروكسموكسير_باكيندس_هتبس_بروكسموكس_هتب_سيسيون_ريكويست` | `proxmoxer.backends.https.ProxmoxHttpSession.request` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير` | `proxmoxer.backends.https.JsonSerializer` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_جلب_اكسيبت_أنواع` | `proxmoxer.backends.https.JsonSerializer.get_accept_types` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_لودس` | `proxmoxer.backends.https.JsonSerializer.loads` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_لودس_يرورس` | `proxmoxer.backends.https.JsonSerializer.loads_errors` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جلب_ملف_حجم` | `proxmoxer.backends.https.get_file_size` | دالة |
| `بروكسموكسير_باكيندس_هتبس_جلب_ملف_حجم_بارتيال` | `proxmoxer.backends.https.get_file_size_partial` | دالة |
| `بروكسموكسير_تولس_تاسكس_تاسكس` | `proxmoxer.tools.tasks.Tasks` | دالة |
| `بروكسموكسير_تولس_تاسكس_تاسكس_بلوكينج_ستاتوس` | `proxmoxer.tools.tasks.Tasks.blocking_status` | دالة |
| `بروكسموكسير_تولس_تاسكس_تاسكس_ديكود_سجل` | `proxmoxer.tools.tasks.Tasks.decode_log` | دالة |
| `بروكسموكسير_تولس_تاسكس_تاسكس_ديكود_وبيد` | `proxmoxer.tools.tasks.Tasks.decode_upid` | دالة |
| `بروكسموكسير_تولس_فيليس_تشيكسوم_معلومات` | `proxmoxer.tools.files.ChecksumInfo` | دالة |
| `بروكسموكسير_تولس_فيليس_سوبورتيد_تشيكسومس` | `proxmoxer.tools.files.SupportedChecksums` | دالة |
| `بروكسموكسير_تولس_فيليس_فيليس` | `proxmoxer.tools.files.Files` | دالة |
| `بروكسموكسير_تولس_فيليس_فيليس_جلب_تشيكسومس_فروم_ملف_ورل` | `proxmoxer.tools.files.Files.get_checksums_from_file_url` | دالة |
| `بروكسموكسير_تولس_فيليس_فيليس_جلب_ملف_معلومات` | `proxmoxer.tools.files.Files.get_file_info` | دالة |
| `بروكسموكسير_تولس_فيليس_فيليس_دونلود_ملف_إلى_ستوراج` | `proxmoxer.tools.files.Files.download_file_to_storage` | دالة |
| `بروكسموكسير_تولس_فيليس_فيليس_وبلود_لوكال_ملف_إلى_ستوراج` | `proxmoxer.tools.files.Files.upload_local_file_to_storage` | دالة |
| `بروكسموكسير_كور_إعداد_فيلور` | `proxmoxer.core.config_failure` | دالة |
| `بروكسموكسير_كور_اوثينتيكاتيون_خطأ` | `proxmoxer.core.AuthenticationError` | دالة |
| `بروكسموكسير_كور_بروكسموكس_API` | `proxmoxer.core.ProxmoxAPI` | دالة |
| `بروكسموكسير_كور_بروكسموكس_API_جلب_توكينس` | `proxmoxer.core.ProxmoxAPI.get_tokens` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك` | `proxmoxer.core.ProxmoxResource` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_إنشاء` | `proxmoxer.core.ProxmoxResource.create` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_احذف` | `proxmoxer.core.ProxmoxResource.delete` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_بوت` | `proxmoxer.core.ProxmoxResource.put` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_بوست` | `proxmoxer.core.ProxmoxResource.post` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_جلب` | `proxmoxer.core.ProxmoxResource.get` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_ضبط` | `proxmoxer.core.ProxmoxResource.set` | دالة |
| `بروكسموكسير_كور_بروكسموكس_ريساورك_ورل_اربط` | `proxmoxer.core.ProxmoxResource.url_join` | دالة |
| `بروكسموكسير_كور_ريساورك_استثناء` | `proxmoxer.core.ResourceException` | دالة |
| `بروكسموكسير_باكيندس_لوكال_PIPE` | `proxmoxer.backends.local.PIPE` | ثابت |
| `بروكسموكسير_باكيندس_هتبس_SSL_وفيرفلو_ثريشولد` | `proxmoxer.backends.https.SSL_OVERFLOW_THRESHOLD` | ثابت |
| `بروكسموكسير_باكيندس_هتبس_ستريمينج_SIZE_ثريشولد` | `proxmoxer.backends.https.STREAMING_SIZE_THRESHOLD` | ثابت |
| `بروكسموكسير_تولس_تشيكسوم_CHUNK_SIZE` | `proxmoxer.tools.CHECKSUM_CHUNK_SIZE` | ثابت |
| `بروكسموكسير_تولس_فيليس_تشيكسوم_CHUNK_SIZE` | `proxmoxer.tools.files.CHECKSUM_CHUNK_SIZE` | ثابت |
