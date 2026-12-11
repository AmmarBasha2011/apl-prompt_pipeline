"""مولّد تلقائياً — مكتبة prompt_pipeline لـ APL.

مكتبة prompt_pipeline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prompt_pipeline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMPT_PIPELINE_FUNCS = {
    "برومبت_بيبيلين_أنواع_برومبت_إعداد": "prompt_pipeline.types.PromptConfig",
    "برومبت_بيبيلين_أنواع_برومبت_كونتيكست": "prompt_pipeline.types.PromptContext",
    "برومبت_بيبيلين_أنواع_برومبت_كونتيكست_جلب_فار": "prompt_pipeline.types.PromptContext.get_var",
    "برومبت_بيبيلين_أنواع_برومبت_كونتيكست_ضبط_فار": "prompt_pipeline.types.PromptContext.set_var",
    "برومبت_بيبيلين_أنواع_بيبيلين_ريسبونس": "prompt_pipeline.types.PipelineResponse",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين": "prompt_pipeline.pipeline.PromptPipeline",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_أضف_برومبت": "prompt_pipeline.pipeline.PromptPipeline.add_prompt",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_امسح": "prompt_pipeline.pipeline.PromptPipeline.clear",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_فورمات": "prompt_pipeline.pipeline.PromptPipeline.format",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_كونتيكست": "prompt_pipeline.pipeline.PromptPipeline.context",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_كونفيجور": "prompt_pipeline.pipeline.PromptPipeline.configure",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_موديل": "prompt_pipeline.pipeline.PromptPipeline.model",
    "برومبت_بيبيلين_بيبيلين_برومبت_بيبيلين_يكسيكوت": "prompt_pipeline.pipeline.PromptPipeline.execute",
    "برومبت_بيبيلين_ديكوراتورس_برومبت": "prompt_pipeline.decorators.prompt",
}

PROMPT_PIPELINE_CONSTS = {
}

IMPORT_MODULES = ['prompt_pipeline', 'prompt_pipeline.decorators', 'prompt_pipeline.pipeline', 'prompt_pipeline.prompt', 'prompt_pipeline.types']
IMPORT_CHECK = r"(?<![\w.])(?:prompt_pipeline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMPT_PIPELINE_HELP = [
    "# prompt_pipeline - مكتبة prompt_pipeline للغة APL",
]

_PROMPT_PIPELINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prompt_pipeline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMPT_PIPELINE_CONSTS:
        return PROMPT_PIPELINE_CONSTS[word]
    if word in PROMPT_PIPELINE_FUNCS:
        return PROMPT_PIPELINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMPT_PIPELINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMPT_PIPELINE_TOKEN.sub(_prompt_pipeline_replace, text)
