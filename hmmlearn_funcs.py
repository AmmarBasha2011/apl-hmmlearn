"""مولّد تلقائياً — مكتبة hmmlearn لـ APL.

نماذج ماركوف المخفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hmmlearn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HMMLEARN_FUNCS = {
    "ماركوف_أساس_أساس_HMM": "hmmlearn.base.BaseHMM",
    "ماركوف_أساس_أساس_HMM_بيك": "hmmlearn.base.BaseHMM.bic",
    "ماركوف_أساس_أساس_HMM_جلب_ستاتيوناري_ديستريبوتيون": "hmmlearn.base.BaseHMM.get_stationary_distribution",
    "ماركوف_أساس_أساس_HMM_ضبط_فيت_ريكويست": "hmmlearn.base.BaseHMM.set_fit_request",
    "ماركوف_أساس_أساس_HMM_يك": "hmmlearn.base.BaseHMM.aic",
    "ماركوف_أساس_فارياتيونال_أساس_HMM": "hmmlearn.base.VariationalBaseHMM",
    "ماركوف_أساس_كونفيرجينك_مونيتور": "hmmlearn.base.ConvergenceMonitor",
    "ماركوف_أساس_كونفيرجينك_مونيتور_ريبورت": "hmmlearn.base.ConvergenceMonitor.report",
    "ماركوف_إحصاءات_سجل_مولتيفاريات_نورمال_دينسيتي": "hmmlearn.stats.log_multivariate_normal_density",
    "ماركوف_فهم_فارياتيونال_جاوسيان_HMM": "hmmlearn.vhmm.VariationalGaussianHMM",
    "ماركوف_فهم_فارياتيونال_كاتيجوريكال_HMM": "hmmlearn.vhmm.VariationalCategoricalHMM",
    "ماركوف_هم_بويسون_HMM": "hmmlearn.hmm.PoissonHMM",
    "ماركوف_هم_جاوسيان_HMM": "hmmlearn.hmm.GaussianHMM",
    "ماركوف_هم_جمهم": "hmmlearn.hmm.GMMHMM",
    "ماركوف_هم_كاتيجوريكال_HMM": "hmmlearn.hmm.CategoricalHMM",
    "ماركوف_هم_كاتيجوريكال_HMM_بريديكت": "hmmlearn.hmm.CategoricalHMM.predict",
    "ماركوف_هم_كاتيجوريكال_HMM_بريديكت_بروبا": "hmmlearn.hmm.CategoricalHMM.predict_proba",
    "ماركوف_هم_كاتيجوريكال_HMM_ديكود": "hmmlearn.hmm.CategoricalHMM.decode",
    "ماركوف_هم_كاتيجوريكال_HMM_سكور": "hmmlearn.hmm.CategoricalHMM.score",
    "ماركوف_هم_كاتيجوريكال_HMM_سكور_سامبليس": "hmmlearn.hmm.CategoricalHMM.score_samples",
    "ماركوف_هم_كاتيجوريكال_HMM_عينة": "hmmlearn.hmm.CategoricalHMM.sample",
    "ماركوف_هم_كاتيجوريكال_HMM_فيت": "hmmlearn.hmm.CategoricalHMM.fit",
    "ماركوف_هم_مولتينوميال_HMM": "hmmlearn.hmm.MultinomialHMM",
    "ماركوف_وتيلس_سجل_نورماليز": "hmmlearn.utils.log_normalize",
    "ماركوف_وتيلس_فيل_كوفارس": "hmmlearn.utils.fill_covars",
    "ماركوف_وتيلس_نورماليز": "hmmlearn.utils.normalize",
}

HMMLEARN_CONSTS = {
}

IMPORT_MODULES = ['hmmlearn', 'hmmlearn.base', 'hmmlearn.hmm', 'hmmlearn.stats', 'hmmlearn.utils', 'hmmlearn.vhmm']
IMPORT_CHECK = r"(?<![\w.])(?:hmmlearn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HMMLEARN_HELP = [
    "# hmmlearn - نماذج ماركوف المخفية",
]

_HMMLEARN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hmmlearn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HMMLEARN_CONSTS:
        return HMMLEARN_CONSTS[word]
    if word in HMMLEARN_FUNCS:
        return HMMLEARN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HMMLEARN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HMMLEARN_TOKEN.sub(_hmmlearn_replace, text)
