"""مولّد تلقائياً — مكتبة dependency_metrics لـ APL.

مكتبة dependency_metrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dependency_metrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEPENDENCY_METRICS_FUNCS = {
    "ديبيندينسي_ميتريكس_بارسينج_وتيلس_بارس_فيرسيون": "dependency_metrics.parsing_utils.parse_version",
    "ديبيندينسي_ميتريكس_بارسينج_وتيلس_بيهيند": "dependency_metrics.parsing_utils.behind",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_بيب": "dependency_metrics.package_managers.pip.Pip",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_بيب_قائمة": "dependency_metrics.package_managers.pip.Pip.list",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_جلب_إجمالي_عدد_فور_بيب": "dependency_metrics.package_managers.pip.get_total_count_for_pip",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_بيب_جلب_اوتداتيد_بيب_باكاجيس": "dependency_metrics.package_managers.pip.get_outdated_pip_packages",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_تكرار_اوتداتيد_باكاجيس": "dependency_metrics.package_managers.utils.iter_outdated_packages",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_جلب_إجمالي_باكاج_عدد": "dependency_metrics.package_managers.utils.get_total_package_count",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_جلب_اوتداتيد_باكاجيس": "dependency_metrics.package_managers.utils.get_outdated_packages",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_بارس_يارن_قائمة": "dependency_metrics.package_managers.yarn.parse_yarn_list",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_بول_لاتيست_فيرسيون": "dependency_metrics.package_managers.yarn.pull_latest_version",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_جلب_إجمالي_عدد_فور_يارن": "dependency_metrics.package_managers.yarn.get_total_count_for_yarn",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_جلب_اوتداتيد_يارن_باكاجيس": "dependency_metrics.package_managers.yarn.get_outdated_yarn_packages",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن": "dependency_metrics.package_managers.yarn.Yarn",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_فيرسيون": "dependency_metrics.package_managers.yarn.Yarn.version",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_قائمة": "dependency_metrics.package_managers.yarn.Yarn.list",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_يارن_لاتيست_فيرسيون": "dependency_metrics.package_managers.yarn.Yarn.latest_version",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_جلب_متري_اسم_فور_إحصاءات_مفتاح": "dependency_metrics.datadog_utils.get_metric_name_for_stats_key",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_جلب_متري_اسم_فور_باكاج_ماناجير": "dependency_metrics.datadog_utils.get_metric_name_for_package_manager",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_سيند_إحصاءات_إلى_داتادوج": "dependency_metrics.datadog_utils.send_stats_to_datadog",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_سيند_متري": "dependency_metrics.datadog_utils.send_metric",
    "ديبيندينسي_ميتريكس_كونستانتس_متري_نوع": "dependency_metrics.constants.MetricType",
    "ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_خيارات": "dependency_metrics.constants.MetricType.options",
    "ديبيندينسي_ميتريكس_ميتريكس_برينت_باكاجيس_تابل": "dependency_metrics.metrics.print_packages_table",
    "ديبيندينسي_ميتريكس_ميتريكس_بويلد_باكاجيس_تابل": "dependency_metrics.metrics.build_packages_table",
    "ديبيندينسي_ميتريكس_ميتريكس_جلب_اوتداتيد_باكاج_إحصاءات": "dependency_metrics.metrics.get_outdated_package_stats",
    "ديبيندينسي_ميتريكس_ميتريكس_جلب_باكاج_إحصاءات": "dependency_metrics.metrics.get_package_stats",
    "ديبيندينسي_ميتريكس_ميتريكس_مين": "dependency_metrics.metrics.main",
    "ديبيندينسي_ميتريكس_يكسيبتيونس_كراش": "dependency_metrics.exceptions.Crash",
}

DEPENDENCY_METRICS_CONSTS = {
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_PIP": "dependency_metrics.package_managers.utils.PIP",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_وتيلس_YARN": "dependency_metrics.package_managers.utils.YARN",
    "ديبيندينسي_ميتريكس_باكاج_ماناجيرس_يارن_ونكنون_فيرسيون": "dependency_metrics.package_managers.yarn.UNKNOWN_VERSION",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_PIP": "dependency_metrics.datadog_utils.PIP",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_REPO": "dependency_metrics.datadog_utils.REPO",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_YARN": "dependency_metrics.datadog_utils.YARN",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_داتادوج_API_KEY": "dependency_metrics.datadog_utils.DATADOG_API_KEY",
    "ديبيندينسي_ميتريكس_داتادوج_وتيلس_داتادوج_APP_KEY": "dependency_metrics.datadog_utils.DATADOG_APP_KEY",
    "ديبيندينسي_ميتريكس_كونستانتس_PIP": "dependency_metrics.constants.PIP",
    "ديبيندينسي_ميتريكس_كونستانتس_REPO": "dependency_metrics.constants.REPO",
    "ديبيندينسي_ميتريكس_كونستانتس_YARN": "dependency_metrics.constants.YARN",
    "ديبيندينسي_ميتريكس_كونستانتس_داتادوج_API_KEY": "dependency_metrics.constants.DATADOG_API_KEY",
    "ديبيندينسي_ميتريكس_كونستانتس_داتادوج_APP_KEY": "dependency_metrics.constants.DATADOG_APP_KEY",
    "ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_COUNT": "dependency_metrics.constants.MetricType.COUNT",
    "ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_GAUGE": "dependency_metrics.constants.MetricType.GAUGE",
    "ديبيندينسي_ميتريكس_كونستانتس_متري_نوع_RATE": "dependency_metrics.constants.MetricType.RATE",
    "ديبيندينسي_ميتريكس_كونستانتس_ونكنون_فيرسيون": "dependency_metrics.constants.UNKNOWN_VERSION",
    "ديبيندينسي_ميتريكس_ميتريكس_PIP": "dependency_metrics.metrics.PIP",
    "ديبيندينسي_ميتريكس_ميتريكس_YARN": "dependency_metrics.metrics.YARN",
}

IMPORT_MODULES = ['dependency_metrics', 'dependency_metrics.constants', 'dependency_metrics.datadog_utils', 'dependency_metrics.exceptions', 'dependency_metrics.metrics', 'dependency_metrics.package_managers.pip', 'dependency_metrics.package_managers.utils', 'dependency_metrics.package_managers.yarn', 'dependency_metrics.parsing_utils']
IMPORT_CHECK = r"(?<![\w.])(?:dependency_metrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEPENDENCY_METRICS_HELP = [
    "# dependency_metrics - مكتبة dependency_metrics للغة APL",
]

_DEPENDENCY_METRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dependency_metrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEPENDENCY_METRICS_CONSTS:
        return DEPENDENCY_METRICS_CONSTS[word]
    if word in DEPENDENCY_METRICS_FUNCS:
        return DEPENDENCY_METRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEPENDENCY_METRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEPENDENCY_METRICS_TOKEN.sub(_dependency_metrics_replace, text)
