# مكتبة irides_prism للغة APL

مكتبة irides_prism للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `irides_prism`.

## التثبيت

```
عمار مكتبة تحميل irides_prism
```

أو من داخل مشروعك:

```apl
استورد irides_prism
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `irides_prism`، فلازم تكون متسطبة:

```
pip install irides-prism
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 51، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يريديس_بريسم_بلوجين_بريسم_بلوجين` | `irides_prism.plugin.PrismPlugin` | دالة |
| `يريديس_بريسم_بلوجين_بريسم_بلوجين_شغّل` | `irides_prism.plugin.PrismPlugin.run` | دالة |
| `يريديس_بريسم_بلوجين_جلب_بلوجين` | `irides_prism.plugin.get_plugin` | دالة |
| `يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست` | `irides_prism.detectors.base.ScanContext` | دالة |
| `يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_اقرأ_نص` | `irides_prism.detectors.base.ScanContext.read_text` | دالة |
| `يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_ريل_مسار` | `irides_prism.detectors.base.ScanContext.rel_path` | دالة |
| `يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_فيليس_ناميد` | `irides_prism.detectors.base.ScanContext.files_named` | دالة |
| `يريديس_بريسم_ديتيكتورس_أساس_سكان_كونتيكست_فيليس_ويث_سوفيكس` | `irides_prism.detectors.base.ScanContext.files_with_suffix` | دالة |
| `يريديس_بريسم_ديتيكتورس_تيتشنولوجي_ديتيكتور_تيتشنولوجي_ديتيكتور` | `irides_prism.detectors.technology_detector.TechnologyDetector` | دالة |
| `يريديس_بريسم_ديتيكتورس_تيتشنولوجي_ديتيكتور_تيتشنولوجي_ديتيكتور_ديتيكت` | `irides_prism.detectors.technology_detector.TechnologyDetector.detect` | دالة |
| `يريديس_بريسم_ديتيكتورس_داتاباس_ديتيكتور_داتاباس_ديتيكتور` | `irides_prism.detectors.database_detector.DatabaseDetector` | دالة |
| `يريديس_بريسم_ديتيكتورس_داتاباس_ديتيكتور_داتاباس_ديتيكتور_ديتيكت` | `irides_prism.detectors.database_detector.DatabaseDetector.detect` | دالة |
| `يريديس_بريسم_رونير_شغّل_بريسم` | `irides_prism.runner.run_prism` | دالة |
| `يريديس_بريسم_رينديرير_ريندير_تيتشنولوجي_ماركدون` | `irides_prism.renderer.render_technology_markdown` | دالة |
| `يريديس_بريسم_رينديرير_ريندير_داتاباس_ماركدون` | `irides_prism.renderer.render_database_markdown` | دالة |
| `يريديس_بريسم_سيكوريتي_ريداكت_سيكريتس` | `irides_prism.security.redact_secrets` | دالة |
| `يريديس_بريسم_سيكوريتي_سانيتيز_كونيكتيون_وري` | `irides_prism.security.sanitize_connection_uri` | دالة |
| `يريديس_بريسم_سيكوريتي_هل_الويد_سكان_ملف` | `irides_prism.security.is_allowed_scan_file` | دالة |
| `يريديس_بريسم_سيكوريتي_هل_بيناري_ملف` | `irides_prism.security.is_binary_file` | دالة |
| `يريديس_بريسم_سيكوريتي_هل_سينسيتيف_ملف` | `irides_prism.security.is_sensitive_file` | دالة |
| `يريديس_بريسم_سيكوريتي_هل_يكسكلوديد_دير` | `irides_prism.security.is_excluded_dir` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_بارس_ريموت_ورل` | `irides_prism.vcs.pr_provider.parse_remote_url` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_بول_ريكويست_بروفيدير` | `irides_prism.vcs.pr_provider.PullRequestProvider` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_بول_ريكويست_بروفيدير_افتح_ور_حدّث_بر` | `irides_prism.vcs.pr_provider.PullRequestProvider.open_or_update_pr` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_جلب_بر_بروفيدير` | `irides_prism.vcs.pr_provider.get_pr_provider` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_جيت_لاب_ميرج_ريكويست_بروفيدير` | `irides_prism.vcs.pr_provider.GitLabMergeRequestProvider` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_جيت_لاب_ميرج_ريكويست_بروفيدير_افتح_ور_حدّث_بر` | `irides_prism.vcs.pr_provider.GitLabMergeRequestProvider.open_or_update_pr` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_جيت_هوب_بول_ريكويست_بروفيدير` | `irides_prism.vcs.pr_provider.GitHubPullRequestProvider` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_جيت_هوب_بول_ريكويست_بروفيدير_افتح_ور_حدّث_بر` | `irides_prism.vcs.pr_provider.GitHubPullRequestProvider.open_or_update_pr` | دالة |
| `يريديس_بريسم_فكس_بر_بروفيدير_ريموت_ريبو_معلومات` | `irides_prism.vcs.pr_provider.RemoteRepoInfo` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك` | `irides_prism.vcs.git_workspace.GitWorkspace` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_بريبار_برانتش` | `irides_prism.vcs.git_workspace.GitWorkspace.prepare_branch` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_ديتيكت_أساس_برانتش` | `irides_prism.vcs.git_workspace.GitWorkspace.detect_base_branch` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_كوميت_اند_بوش` | `irides_prism.vcs.git_workspace.GitWorkspace.commit_and_push` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_جيت_وركسباك_ينسور_كلين` | `irides_prism.vcs.git_workspace.GitWorkspace.ensure_clean` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_هل_جيت_ريبو` | `irides_prism.vcs.git_workspace.is_git_repo` | دالة |
| `يريديس_بريسم_فكس_جيت_وركسباك_هل_جيت_ورل` | `irides_prism.vcs.git_workspace.is_git_url` | دالة |
| `يريديس_بريسم_كلي_ستاندالون_أضف_بريسم_ارجومينتس` | `irides_prism.cli_standalone.add_prism_arguments` | دالة |
| `يريديس_بريسم_كلي_ستاندالون_بويلد_ستاندالون_بارسير` | `irides_prism.cli_standalone.build_standalone_parser` | دالة |
| `يريديس_بريسم_كلي_ستاندالون_خيارات_فروم_ارجس` | `irides_prism.cli_standalone.options_from_args` | دالة |
| `يريديس_بريسم_كلي_ستاندالون_مين` | `irides_prism.cli_standalone.main` | دالة |
| `يريديس_بريسم_لياوت_بروجيكت_لياوت_ريسولفير` | `irides_prism.layout.ProjectLayoutResolver` | دالة |
| `يريديس_بريسم_لياوت_بروجيكت_لياوت_ريسولفير_ريسولف` | `irides_prism.layout.ProjectLayoutResolver.resolve` | دالة |
| `يريديس_بريسم_موديلس_بر_اوتكوم` | `irides_prism.models.PrOutcome` | دالة |
| `يريديس_بريسم_موديلس_بروجيكت_بريسم_نتيجة` | `irides_prism.models.ProjectPrismResult` | دالة |
| `يريديس_بريسم_موديلس_بروجيكت_تارجيت` | `irides_prism.models.ProjectTarget` | دالة |
| `يريديس_بريسم_موديلس_بريسم_خيارات` | `irides_prism.models.PrismOptions` | دالة |
| `يريديس_بريسم_موديلس_بريسم_ريبورت` | `irides_prism.models.PrismReport` | دالة |
| `يريديس_بريسم_موديلس_ملف_اكتب_اوتكوم` | `irides_prism.models.FileWriteOutcome` | دالة |
| `يريديس_بريسم_وريتير_اكتب_ماناجيد_دوك` | `irides_prism.writer.write_managed_doc` | دالة |
| `يريديس_بريسم_ي_ريفينير_ريفين_ويث_ي` | `irides_prism.ai_refiner.refine_with_ai` | دالة |
| `يريديس_بريسم_سيكوريتي_MAX_SCAN_FILE_BYTES` | `irides_prism.security.MAX_SCAN_FILE_BYTES` | ثابت |
