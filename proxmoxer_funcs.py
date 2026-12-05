"""مولّد تلقائياً — مكتبة proxmoxer لـ APL.

مكتبة proxmoxer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية proxmoxer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROXMOXER_FUNCS = {
    "بروكسموكسير_باكيندس_سش_باراميكو_باكيند": "proxmoxer.backends.ssh_paramiko.Backend",
    "بروكسموكسير_باكيندس_سش_باراميكو_سش_باراميكو_سيسيون": "proxmoxer.backends.ssh_paramiko.SshParamikoSession",
    "بروكسموكسير_باكيندس_سش_باراميكو_سش_باراميكو_سيسيون_وبلود_ملف_وبج": "proxmoxer.backends.ssh_paramiko.SshParamikoSession.upload_file_obj",
    "بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير": "proxmoxer.backends.command_base.JsonSimpleSerializer",
    "بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير_لودس": "proxmoxer.backends.command_base.JsonSimpleSerializer.loads",
    "بروكسموكسير_باكيندس_كوماند_أساس_جسون_سيمبل_سيرياليزير_لودس_يرورس": "proxmoxer.backends.command_base.JsonSimpleSerializer.loads_errors",
    "بروكسموكسير_باكيندس_كوماند_أساس_ريسبونس": "proxmoxer.backends.command_base.Response",
    "بروكسموكسير_باكيندس_كوماند_أساس_شيل_اربط": "proxmoxer.backends.command_base.shell_join",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند": "proxmoxer.backends.command_base.CommandBaseBackend",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_أساس_ورل": "proxmoxer.backends.command_base.CommandBaseBackend.get_base_url",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_سيرياليزير": "proxmoxer.backends.command_base.CommandBaseBackend.get_serializer",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_باكيند_جلب_سيسيون": "proxmoxer.backends.command_base.CommandBaseBackend.get_session",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون": "proxmoxer.backends.command_base.CommandBaseSession",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون_ريكويست": "proxmoxer.backends.command_base.CommandBaseSession.request",
    "بروكسموكسير_باكيندس_كوماند_أساس_كوماند_أساس_سيسيون_وبلود_ملف_وبج": "proxmoxer.backends.command_base.CommandBaseSession.upload_file_obj",
    "بروكسموكسير_باكيندس_لوكال_باكيند": "proxmoxer.backends.local.Backend",
    "بروكسموكسير_باكيندس_لوكال_لوكال_سيسيون": "proxmoxer.backends.local.LocalSession",
    "بروكسموكسير_باكيندس_لوكال_لوكال_سيسيون_وبلود_ملف_وبج": "proxmoxer.backends.local.LocalSession.upload_file_obj",
    "بروكسموكسير_باكيندس_هتبس_باكيند": "proxmoxer.backends.https.Backend",
    "بروكسموكسير_باكيندس_هتبس_باكيند_جلب_أساس_ورل": "proxmoxer.backends.https.Backend.get_base_url",
    "بروكسموكسير_باكيندس_هتبس_باكيند_جلب_توكينس": "proxmoxer.backends.https.Backend.get_tokens",
    "بروكسموكسير_باكيندس_هتبس_باكيند_جلب_سيرياليزير": "proxmoxer.backends.https.Backend.get_serializer",
    "بروكسموكسير_باكيندس_هتبس_باكيند_جلب_سيسيون": "proxmoxer.backends.https.Backend.get_session",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_ابي_توكين_اوث": "proxmoxer.backends.https.ProxmoxHTTPApiTokenAuth",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث": "proxmoxer.backends.https.ProxmoxHTTPAuth",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس": "proxmoxer.backends.https.ProxmoxHTTPAuthBase",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس_جلب_توكينس": "proxmoxer.backends.https.ProxmoxHTTPAuthBase.get_tokens",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_أساس_جلب_كوكيس": "proxmoxer.backends.https.ProxmoxHTTPAuthBase.get_cookies",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_جلب_توكينس": "proxmoxer.backends.https.ProxmoxHTTPAuth.get_tokens",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_HTTP_اوث_جلب_كوكيس": "proxmoxer.backends.https.ProxmoxHTTPAuth.get_cookies",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_هتب_سيسيون": "proxmoxer.backends.https.ProxmoxHttpSession",
    "بروكسموكسير_باكيندس_هتبس_بروكسموكس_هتب_سيسيون_ريكويست": "proxmoxer.backends.https.ProxmoxHttpSession.request",
    "بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير": "proxmoxer.backends.https.JsonSerializer",
    "بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_جلب_اكسيبت_أنواع": "proxmoxer.backends.https.JsonSerializer.get_accept_types",
    "بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_لودس": "proxmoxer.backends.https.JsonSerializer.loads",
    "بروكسموكسير_باكيندس_هتبس_جسون_سيرياليزير_لودس_يرورس": "proxmoxer.backends.https.JsonSerializer.loads_errors",
    "بروكسموكسير_باكيندس_هتبس_جلب_ملف_حجم": "proxmoxer.backends.https.get_file_size",
    "بروكسموكسير_باكيندس_هتبس_جلب_ملف_حجم_بارتيال": "proxmoxer.backends.https.get_file_size_partial",
    "بروكسموكسير_تولس_تاسكس_تاسكس": "proxmoxer.tools.tasks.Tasks",
    "بروكسموكسير_تولس_تاسكس_تاسكس_بلوكينج_ستاتوس": "proxmoxer.tools.tasks.Tasks.blocking_status",
    "بروكسموكسير_تولس_تاسكس_تاسكس_ديكود_سجل": "proxmoxer.tools.tasks.Tasks.decode_log",
    "بروكسموكسير_تولس_تاسكس_تاسكس_ديكود_وبيد": "proxmoxer.tools.tasks.Tasks.decode_upid",
    "بروكسموكسير_تولس_فيليس_تشيكسوم_معلومات": "proxmoxer.tools.files.ChecksumInfo",
    "بروكسموكسير_تولس_فيليس_سوبورتيد_تشيكسومس": "proxmoxer.tools.files.SupportedChecksums",
    "بروكسموكسير_تولس_فيليس_فيليس": "proxmoxer.tools.files.Files",
    "بروكسموكسير_تولس_فيليس_فيليس_جلب_تشيكسومس_فروم_ملف_ورل": "proxmoxer.tools.files.Files.get_checksums_from_file_url",
    "بروكسموكسير_تولس_فيليس_فيليس_جلب_ملف_معلومات": "proxmoxer.tools.files.Files.get_file_info",
    "بروكسموكسير_تولس_فيليس_فيليس_دونلود_ملف_إلى_ستوراج": "proxmoxer.tools.files.Files.download_file_to_storage",
    "بروكسموكسير_تولس_فيليس_فيليس_وبلود_لوكال_ملف_إلى_ستوراج": "proxmoxer.tools.files.Files.upload_local_file_to_storage",
    "بروكسموكسير_كور_إعداد_فيلور": "proxmoxer.core.config_failure",
    "بروكسموكسير_كور_اوثينتيكاتيون_خطأ": "proxmoxer.core.AuthenticationError",
    "بروكسموكسير_كور_بروكسموكس_API": "proxmoxer.core.ProxmoxAPI",
    "بروكسموكسير_كور_بروكسموكس_API_جلب_توكينس": "proxmoxer.core.ProxmoxAPI.get_tokens",
    "بروكسموكسير_كور_بروكسموكس_ريساورك": "proxmoxer.core.ProxmoxResource",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_إنشاء": "proxmoxer.core.ProxmoxResource.create",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_احذف": "proxmoxer.core.ProxmoxResource.delete",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_بوت": "proxmoxer.core.ProxmoxResource.put",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_بوست": "proxmoxer.core.ProxmoxResource.post",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_جلب": "proxmoxer.core.ProxmoxResource.get",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_ضبط": "proxmoxer.core.ProxmoxResource.set",
    "بروكسموكسير_كور_بروكسموكس_ريساورك_ورل_اربط": "proxmoxer.core.ProxmoxResource.url_join",
    "بروكسموكسير_كور_ريساورك_استثناء": "proxmoxer.core.ResourceException",
}

PROXMOXER_CONSTS = {
    "بروكسموكسير_باكيندس_لوكال_PIPE": "proxmoxer.backends.local.PIPE",
    "بروكسموكسير_باكيندس_هتبس_SSL_وفيرفلو_ثريشولد": "proxmoxer.backends.https.SSL_OVERFLOW_THRESHOLD",
    "بروكسموكسير_باكيندس_هتبس_ستريمينج_SIZE_ثريشولد": "proxmoxer.backends.https.STREAMING_SIZE_THRESHOLD",
    "بروكسموكسير_تولس_تشيكسوم_CHUNK_SIZE": "proxmoxer.tools.CHECKSUM_CHUNK_SIZE",
    "بروكسموكسير_تولس_فيليس_تشيكسوم_CHUNK_SIZE": "proxmoxer.tools.files.CHECKSUM_CHUNK_SIZE",
}

IMPORT_MODULES = ['proxmoxer', 'proxmoxer.backends.command_base', 'proxmoxer.backends.https', 'proxmoxer.backends.local', 'proxmoxer.backends.ssh_paramiko', 'proxmoxer.core', 'proxmoxer.tools', 'proxmoxer.tools.files', 'proxmoxer.tools.tasks']
IMPORT_CHECK = r"(?<![\w.])(?:proxmoxer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROXMOXER_HELP = [
    "# proxmoxer - مكتبة proxmoxer للغة APL",
]

_PROXMOXER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _proxmoxer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROXMOXER_CONSTS:
        return PROXMOXER_CONSTS[word]
    if word in PROXMOXER_FUNCS:
        return PROXMOXER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROXMOXER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROXMOXER_TOKEN.sub(_proxmoxer_replace, text)
