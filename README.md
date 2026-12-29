Last updated: 2026-12-08

# مكتبة dependency_metrics للغة APL

مكتبة dependency_metrics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dependency_metrics`.

## التثبيت

```
عمار مكتبة تحميل dependency_metrics
```

أو من داخل مشروعك:

```apl
استورد dependency_metrics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dependency_metrics`، فلازم تكون متسطبة:

```
pip install dependency-metrics
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 29، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبيندينسي_ميتريكس_بارسينج_وتيلس_بارس_فيرسيون` | `dependency_metrics.parsing_utils.parse_version` | دالة |
| `ديبيندينسي_ميتريكس_بارسينج_وتيلس_بيهيند` | `dependency_metrics.parsing_utils.behind` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_بيب` | `dependency_metrics.package_managers.pip.Pip` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_بيب_قائمة` | `dependency_metrics.package_managers.pip.Pip.list` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_جلب_إجمالي_عدد_فور_بيب` | `dependency_metrics.package_managers.pip.get_total_count_for_pip` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_جلب_اوتداتيد_بيب_باكاجيس` | `dependency_metrics.package_managers.pip.get_outdated_pip_packages` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_تكرار_اوتداتيد_باكاجيس` | `dependency_metrics.package_managers.utils.iter_outdated_packages` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_جلب_إجمالي_باكاج_عدد` | `dependency_metrics.package_managers.utils.get_total_package_count` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_جلب_اوتداتيد_باكاجيس` | `dependency_metrics.package_managers.utils.get_outdated_packages` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_بارس_يارن_قائمة` | `dependency_metrics.package_managers.yarn.parse_yarn_list` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_بول_لاتيست_فيرسيون` | `dependency_metrics.package_managers.yarn.pull_latest_version` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_جلب_إجمالي_عدد_فور_يارن` | `dependency_metrics.package_managers.yarn.get_total_count_for_yarn` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_جلب_اوتداتيد_يارن_باكاجيس` | `dependency_metrics.package_managers.yarn.get_outdated_yarn_packages` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن` | `dependency_metrics.package_managers.yarn.Yarn` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_فيرسيون` | `dependency_metrics.package_managers.yarn.Yarn.version` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_قائمة` | `dependency_metrics.package_managers.yarn.Yarn.list` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_لاتيست_فيرسيون` | `dependency_metrics.package_managers.yarn.Yarn.latest_version` | دالة |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_جلب_متري_اسم_فور_إحصاءات_مفتاح` | `dependency_metrics.datadog_utils.get_metric_name_for_stats_key` | دالة |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_جلب_متري_اسم_فور_باكاج_ماناجير` | `dependency_metrics.datadog_utils.get_metric_name_for_package_manager` | دالة |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_سيند_إحصاءات_إلى_داتادوج` | `dependency_metrics.datadog_utils.send_stats_to_datadog` | دالة |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_سيند_متري` | `dependency_metrics.datadog_utils.send_metric` | دالة |
| `ديبيندينسي_ميتريكس_كونستانتس_متري_نوع` | `dependency_metrics.constants.MetricType` | دالة |
| `ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_خيارات` | `dependency_metrics.constants.MetricType.options` | دالة |
| `ديبيندينسي_ميتريكس_ميتريكس_برينت_باكاجيس_تابل` | `dependency_metrics.metrics.print_packages_table` | دالة |
| `ديبيندينسي_ميتريكس_ميتريكس_بويلد_باكاجيس_تابل` | `dependency_metrics.metrics.build_packages_table` | دالة |
| `ديبيندينسي_ميتريكس_ميتريكس_جلب_اوتداتيد_باكاج_إحصاءات` | `dependency_metrics.metrics.get_outdated_package_stats` | دالة |
| `ديبيندينسي_ميتريكس_ميتريكس_جلب_باكاج_إحصاءات` | `dependency_metrics.metrics.get_package_stats` | دالة |
| `ديبيندينسي_ميتريكس_ميتريكس_مين` | `dependency_metrics.metrics.main` | دالة |
| `ديبيندينسي_ميتريكس_يكسيبتيونس_كراش` | `dependency_metrics.exceptions.Crash` | دالة |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_PIP` | `dependency_metrics.package_managers.utils.PIP` | ثابت |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_YARN` | `dependency_metrics.package_managers.utils.YARN` | ثابت |
| `ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_ونكنون_فيرسيون` | `dependency_metrics.package_managers.yarn.UNKNOWN_VERSION` | ثابت |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_PIP` | `dependency_metrics.datadog_utils.PIP` | ثابت |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_REPO` | `dependency_metrics.datadog_utils.REPO` | ثابت |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_YARN` | `dependency_metrics.datadog_utils.YARN` | ثابت |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_داتادوج_API_KEY` | `dependency_metrics.datadog_utils.DATADOG_API_KEY` | ثابت |
| `ديبيندينسي_ميتريكس_داتادوج_وتيلس_داتادوج_APP_KEY` | `dependency_metrics.datadog_utils.DATADOG_APP_KEY` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_PIP` | `dependency_metrics.constants.PIP` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_REPO` | `dependency_metrics.constants.REPO` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_YARN` | `dependency_metrics.constants.YARN` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_داتادوج_API_KEY` | `dependency_metrics.constants.DATADOG_API_KEY` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_داتادوج_APP_KEY` | `dependency_metrics.constants.DATADOG_APP_KEY` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_COUNT` | `dependency_metrics.constants.MetricType.COUNT` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_GAUGE` | `dependency_metrics.constants.MetricType.GAUGE` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_RATE` | `dependency_metrics.constants.MetricType.RATE` | ثابت |
| `ديبيندينسي_ميتريكس_كونستانتس_ونكنون_فيرسيون` | `dependency_metrics.constants.UNKNOWN_VERSION` | ثابت |
| `ديبيندينسي_ميتريكس_ميتريكس_PIP` | `dependency_metrics.metrics.PIP` | ثابت |
| `ديبيندينسي_ميتريكس_ميتريكس_YARN` | `dependency_metrics.metrics.YARN` | ثابت |
