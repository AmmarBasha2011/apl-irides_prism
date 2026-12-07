"""مولّد تلقائياً — مكتبة irides_prism لـ APL.

مكتبة irides_prism للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية irides_prism، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IRIDES_PRISM_FUNCS = {
    "يريديس_بريسم_بلوجين_بريسم_بلوجين": "irides_prism.plugin.PrismPlugin",
    "يريديس_بريسم_بلوجين_بريسم_بلوجين_شغّل": "irides_prism.plugin.PrismPlugin.run",
    "يريديس_بريسم_بلوجين_جلب_بلوجين": "irides_prism.plugin.get_plugin",
    "يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست": "irides_prism.detectors.base.ScanContext",
    "يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_اقرأ_نص": "irides_prism.detectors.base.ScanContext.read_text",
    "يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_ريل_مسار": "irides_prism.detectors.base.ScanContext.rel_path",
    "يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_فيليس_ناميد": "irides_prism.detectors.base.ScanContext.files_named",
    "يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_فيليس_ويث_سوفيكس": "irides_prism.detectors.base.ScanContext.files_with_suffix",
    "يريديس_بريسم_ديتيكتورس_تيتشنولوجي_ديتيكتور_تيتشنولوجي_ديتيكتور": "irides_prism.detectors.technology_detector.TechnologyDetector",
    "يريديس_بريسم_ديتيكتورس_تيتشنولوجي_ديتيكتور_تيتشنولوجي_ديتيكتور_ديتيكت": "irides_prism.detectors.technology_detector.TechnologyDetector.detect",
    "يريديس_بريسم_ديتيكتورس_داتاباس_ديتيكتور_داتاباس_ديتيكتور": "irides_prism.detectors.database_detector.DatabaseDetector",
    "يريديس_بريسم_ديتيكتورس_داتاباس_ديتيكتور_داتاباس_ديتيكتور_ديتيكت": "irides_prism.detectors.database_detector.DatabaseDetector.detect",
    "يريديس_بريسم_رونير_شغّل_بريسم": "irides_prism.runner.run_prism",
    "يريديس_بريسم_رينديرير_ريندير_تيتشنولوجي_ماركدون": "irides_prism.renderer.render_technology_markdown",
    "يريديس_بريسم_رينديرير_ريندير_داتاباس_ماركدون": "irides_prism.renderer.render_database_markdown",
    "يريديس_بريسم_سيكوريتي_ريداكت_سيكريتس": "irides_prism.security.redact_secrets",
    "يريديس_بريسم_سيكوريتي_سانيتيز_كونيكتيون_وري": "irides_prism.security.sanitize_connection_uri",
    "يريديس_بريسم_سيكوريتي_هل_الويد_سكان_ملف": "irides_prism.security.is_allowed_scan_file",
    "يريديس_بريسم_سيكوريتي_هل_بيناري_ملف": "irides_prism.security.is_binary_file",
    "يريديس_بريسم_سيكوريتي_هل_سينسيتيف_ملف": "irides_prism.security.is_sensitive_file",
    "يريديس_بريسم_سيكوريتي_هل_يكسكلوديد_دير": "irides_prism.security.is_excluded_dir",
    "يريديس_بريسم_فكس_بر_بروفيدير_بارس_ريموت_ورل": "irides_prism.vcs.pr_provider.parse_remote_url",
    "يريديس_بريسم_فكس_بر_بروفيدير_بول_ريكويست_بروفيدير": "irides_prism.vcs.pr_provider.PullRequestProvider",
    "يريديس_بريسم_فكس_بر_بروفيدير_بول_ريكويست_بروفيدير_افتح_ور_حدّث_بر": "irides_prism.vcs.pr_provider.PullRequestProvider.open_or_update_pr",
    "يريديس_بريسم_فكس_بر_بروفيدير_جلب_بر_بروفيدير": "irides_prism.vcs.pr_provider.get_pr_provider",
    "يريديس_بريسم_فكس_بر_بروفيدير_جيت_لاب_ميرج_ريكويست_بروفيدير": "irides_prism.vcs.pr_provider.GitLabMergeRequestProvider",
    "يريديس_بريسم_فكس_بر_بروفيدير_جيت_لاب_ميرج_ريكويست_بروفيدير_افتح_ور_حدّث_بر": "irides_prism.vcs.pr_provider.GitLabMergeRequestProvider.open_or_update_pr",
    "يريديس_بريسم_فكس_بر_بروفيدير_جيت_هوب_بول_ريكويست_بروفيدير": "irides_prism.vcs.pr_provider.GitHubPullRequestProvider",
    "يريديس_بريسم_فكس_بر_بروفيدير_جيت_هوب_بول_ريكويست_بروفيدير_افتح_ور_حدّث_بر": "irides_prism.vcs.pr_provider.GitHubPullRequestProvider.open_or_update_pr",
    "يريديس_بريسم_فكس_بر_بروفيدير_ريموت_ريبو_معلومات": "irides_prism.vcs.pr_provider.RemoteRepoInfo",
    "يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك": "irides_prism.vcs.git_workspace.GitWorkspace",
    "يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_بريبار_برانتش": "irides_prism.vcs.git_workspace.GitWorkspace.prepare_branch",
    "يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_ديتيكت_أساس_برانتش": "irides_prism.vcs.git_workspace.GitWorkspace.detect_base_branch",
    "يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_كوميت_اند_بوش": "irides_prism.vcs.git_workspace.GitWorkspace.commit_and_push",
    "يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_ينسور_كلين": "irides_prism.vcs.git_workspace.GitWorkspace.ensure_clean",
    "يريديس_بريسم_فكس_جيت_وركسباك_هل_جيت_ريبو": "irides_prism.vcs.git_workspace.is_git_repo",
    "يريديس_بريسم_فكس_جيت_وركسباك_هل_جيت_ورل": "irides_prism.vcs.git_workspace.is_git_url",
    "يريديس_بريسم_كلي_ستاندالون_أضف_بريسم_ارجومينتس": "irides_prism.cli_standalone.add_prism_arguments",
    "يريديس_بريسم_كلي_ستاندالون_بويلد_ستاندالون_بارسير": "irides_prism.cli_standalone.build_standalone_parser",
    "يريديس_بريسم_كلي_ستاندالون_خيارات_فروم_ارجس": "irides_prism.cli_standalone.options_from_args",
    "يريديس_بريسم_كلي_ستاندالون_مين": "irides_prism.cli_standalone.main",
    "يريديس_بريسم_لياوت_بروجيكت_لياوت_ريسولفير": "irides_prism.layout.ProjectLayoutResolver",
    "يريديس_بريسم_لياوت_بروجيكت_لياوت_ريسولفير_ريسولف": "irides_prism.layout.ProjectLayoutResolver.resolve",
    "يريديس_بريسم_موديلس_بر_اوتكوم": "irides_prism.models.PrOutcome",
    "يريديس_بريسم_موديلس_بروجيكت_بريسم_نتيجة": "irides_prism.models.ProjectPrismResult",
    "يريديس_بريسم_موديلس_بروجيكت_تارجيت": "irides_prism.models.ProjectTarget",
    "يريديس_بريسم_موديلس_بريسم_خيارات": "irides_prism.models.PrismOptions",
    "يريديس_بريسم_موديلس_بريسم_ريبورت": "irides_prism.models.PrismReport",
    "يريديس_بريسم_موديلس_ملف_اكتب_اوتكوم": "irides_prism.models.FileWriteOutcome",
    "يريديس_بريسم_وريتير_اكتب_ماناجيد_دوك": "irides_prism.writer.write_managed_doc",
    "يريديس_بريسم_ي_ريفينير_ريفين_ويث_ي": "irides_prism.ai_refiner.refine_with_ai",
}

IRIDES_PRISM_CONSTS = {
    "يريديس_بريسم_سيكوريتي_MAX_SCAN_FILE_BYTES": "irides_prism.security.MAX_SCAN_FILE_BYTES",
}

IMPORT_MODULES = ['irides_prism', 'irides_prism.ai_refiner', 'irides_prism.cli_standalone', 'irides_prism.detectors.base', 'irides_prism.detectors.database_detector', 'irides_prism.detectors.technology_detector', 'irides_prism.layout', 'irides_prism.models', 'irides_prism.plugin', 'irides_prism.renderer', 'irides_prism.runner', 'irides_prism.security', 'irides_prism.vcs.git_workspace', 'irides_prism.vcs.pr_provider', 'irides_prism.writer']
IMPORT_CHECK = r"(?<![\w.])(?:irides_prism)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IRIDES_PRISM_HELP = [
    "# irides_prism - مكتبة irides_prism للغة APL",
]

_IRIDES_PRISM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _irides_prism_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IRIDES_PRISM_CONSTS:
        return IRIDES_PRISM_CONSTS[word]
    if word in IRIDES_PRISM_FUNCS:
        return IRIDES_PRISM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IRIDES_PRISM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IRIDES_PRISM_TOKEN.sub(_irides_prism_replace, text)
