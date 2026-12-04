"""مولّد تلقائياً — مكتبة sox لـ APL.

مكتبة sox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOX_FUNCS = {
    "سوكس_ترانسفورم_ترانسفورمير": "sox.transform.Transformer",
    "سوكس_ترانسفورم_ترانسفورمير_إحصاءات": "sox.transform.Transformer.stats",
    "سوكس_ترانسفورم_ترانسفورمير_اعكس": "sox.transform.Transformer.reverse",
    "سوكس_ترانسفورم_ترانسفورمير_الباس": "sox.transform.Transformer.allpass",
    "سوكس_ترانسفورم_ترانسفورمير_امسح_يفيكتس": "sox.transform.Transformer.clear_effects",
    "سوكس_ترانسفورم_ترانسفورمير_باس": "sox.transform.Transformer.bass",
    "سوكس_ترانسفورم_ترانسفورمير_باندباس": "sox.transform.Transformer.bandpass",
    "سوكس_ترانسفورم_ترانسفورمير_باندريجيكت": "sox.transform.Transformer.bandreject",
    "سوكس_ترانسفورم_ترانسفورمير_بريفيو": "sox.transform.Transformer.preview",
    "سوكس_ترانسفورم_ترانسفورمير_بوير_سبيكتروم": "sox.transform.Transformer.power_spectrum",
    "سوكس_ترانسفورم_ترانسفورمير_بويلد": "sox.transform.Transformer.build",
    "سوكس_ترانسفورم_ترانسفورمير_بويلد_اري": "sox.transform.Transformer.build_array",
    "سوكس_ترانسفورم_ترانسفورمير_بويلد_ملف": "sox.transform.Transformer.build_file",
    "سوكس_ترانسفورم_ترانسفورمير_بيتش": "sox.transform.Transformer.pitch",
    "سوكس_ترانسفورم_ترانسفورمير_بيكواد": "sox.transform.Transformer.biquad",
    "سوكس_ترانسفورم_ترانسفورمير_بيند": "sox.transform.Transformer.bend",
    "سوكس_ترانسفورم_ترانسفورمير_تأخير": "sox.transform.Transformer.delay",
    "سوكس_ترانسفورم_ترانسفورمير_تريبل": "sox.transform.Transformer.treble",
    "سوكس_ترانسفورم_ترانسفورمير_تريم": "sox.transform.Transformer.trim",
    "سوكس_ترانسفورم_ترانسفورمير_تريمولو": "sox.transform.Transformer.tremolo",
    "سوكس_ترانسفورم_ترانسفورمير_تشانيلس": "sox.transform.Transformer.channels",
    "سوكس_ترانسفورم_ترانسفورمير_تشوروس": "sox.transform.Transformer.chorus",
    "سوكس_ترانسفورم_ترانسفورمير_تيمبو": "sox.transform.Transformer.tempo",
    "سوكس_ترانسفورم_ترانسفورمير_جين": "sox.transform.Transformer.gain",
    "سوكس_ترانسفورم_ترانسفورمير_حالة": "sox.transform.Transformer.stat",
    "سوكس_ترانسفورم_ترانسفورمير_حشو": "sox.transform.Transformer.pad",
    "سوكس_ترانسفورم_ترانسفورمير_دكشيفت": "sox.transform.Transformer.dcshift",
    "سوكس_ترانسفورم_ترانسفورمير_دونسامبل": "sox.transform.Transformer.downsample",
    "سوكس_ترانسفورم_ترانسفورمير_ديمف": "sox.transform.Transformer.deemph",
    "سوكس_ترانسفورم_ترانسفورمير_ريفيرب": "sox.transform.Transformer.reverb",
    "سوكس_ترانسفورم_ترانسفورمير_ريميكس": "sox.transform.Transformer.remix",
    "سوكس_ترانسفورم_ترانسفورمير_سبيد": "sox.transform.Transformer.speed",
    "سوكس_ترانسفورم_ترانسفورمير_ستريتش": "sox.transform.Transformer.stretch",
    "سوكس_ترانسفورم_ترانسفورمير_سواب": "sox.transform.Transformer.swap",
    "سوكس_ترانسفورم_ترانسفورمير_سيلينك": "sox.transform.Transformer.silence",
    "سوكس_ترانسفورم_ترانسفورمير_سينك": "sox.transform.Transformer.sinc",
    "سوكس_ترانسفورم_ترانسفورمير_ضبط_اوتبوت_فورمات": "sox.transform.Transformer.set_output_format",
    "سوكس_ترانسفورم_ترانسفورمير_ضبط_جلوبالس": "sox.transform.Transformer.set_globals",
    "سوكس_ترانسفورم_ترانسفورمير_ضبط_ينبوت_فورمات": "sox.transform.Transformer.set_input_format",
    "سوكس_ترانسفورم_ترانسفورمير_فاد": "sox.transform.Transformer.fade",
    "سوكس_ترانسفورم_ترانسفورمير_فاد_2": "sox.transform.Transformer.vad",
    "سوكس_ترانسفورم_ترانسفورمير_فاسير": "sox.transform.Transformer.phaser",
    "سوكس_ترانسفورم_ترانسفورمير_فلانجير": "sox.transform.Transformer.flanger",
    "سوكس_ترانسفورم_ترانسفورمير_فول": "sox.transform.Transformer.vol",
    "سوكس_ترانسفورم_ترانسفورمير_فير": "sox.transform.Transformer.fir",
    "سوكس_ترانسفورم_ترانسفورمير_كرر": "sox.transform.Transformer.repeat",
    "سوكس_ترانسفورم_ترانسفورمير_كومباند": "sox.transform.Transformer.compand",
    "سوكس_ترانسفورم_ترانسفورمير_كونتراست": "sox.transform.Transformer.contrast",
    "سوكس_ترانسفورم_ترانسفورمير_كونفيرت": "sox.transform.Transformer.convert",
    "سوكس_ترانسفورم_ترانسفورمير_لاودنيس": "sox.transform.Transformer.loudness",
    "سوكس_ترانسفورم_ترانسفورمير_لوباس": "sox.transform.Transformer.lowpass",
    "سوكس_ترانسفورم_ترانسفورمير_معدل": "sox.transform.Transformer.rate",
    "سوكس_ترانسفورم_ترانسفورمير_مكومباند": "sox.transform.Transformer.mcompand",
    "سوكس_ترانسفورم_ترانسفورمير_نورم": "sox.transform.Transformer.norm",
    "سوكس_ترانسفورم_ترانسفورمير_نويسيبروف": "sox.transform.Transformer.noiseprof",
    "سوكس_ترانسفورم_ترانسفورمير_نويسيريد": "sox.transform.Transformer.noisered",
    "سوكس_ترانسفورم_ترانسفورمير_هيغباس": "sox.transform.Transformer.highpass",
    "سوكس_ترانسفورم_ترانسفورمير_هيلبيرت": "sox.transform.Transformer.hilbert",
    "سوكس_ترانسفورم_ترانسفورمير_وبس": "sox.transform.Transformer.oops",
    "سوكس_ترانسفورم_ترانسفورمير_وبسامبل": "sox.transform.Transformer.upsample",
    "سوكس_ترانسفورم_ترانسفورمير_وفيردريف": "sox.transform.Transformer.overdrive",
    "سوكس_ترانسفورم_ترانسفورمير_يتشو": "sox.transform.Transformer.echo",
    "سوكس_ترانسفورم_ترانسفورمير_يتشوس": "sox.transform.Transformer.echos",
    "سوكس_ترانسفورم_ترانسفورمير_يرواكس": "sox.transform.Transformer.earwax",
    "سوكس_ترانسفورم_ترانسفورمير_يكواليزير": "sox.transform.Transformer.equalizer",
    "سوكس_كور_بلي": "sox.core.play",
    "سوكس_كور_سوكس": "sox.core.sox",
    "سوكس_كور_سوكس_خطأ": "sox.core.SoxError",
    "سوكس_كور_سوكسي": "sox.core.soxi",
    "سوكس_كور_سوكسي_خطأ": "sox.core.SoxiError",
    "سوكس_كور_كل_يكوال": "sox.core.all_equal",
    "سوكس_كور_هل_رقم": "sox.core.is_number",
    "سوكس_كومبين_كومبينير": "sox.combine.Combiner",
    "سوكس_كومبين_كومبينير_بريفيو": "sox.combine.Combiner.preview",
    "سوكس_كومبين_كومبينير_بويلد": "sox.combine.Combiner.build",
    "سوكس_كومبين_كومبينير_ضبط_ينبوت_فورمات": "sox.combine.Combiner.set_input_format",
    "سوكس_ملف_معلومات_بيتديبث": "sox.file_info.bitdepth",
    "سوكس_ملف_معلومات_بيترات": "sox.file_info.bitrate",
    "سوكس_ملف_معلومات_تشانيلس": "sox.file_info.channels",
    "سوكس_ملف_معلومات_حالة": "sox.file_info.stat",
    "سوكس_ملف_معلومات_دوراتيون": "sox.file_info.duration",
    "سوكس_ملف_معلومات_سيلينت": "sox.file_info.silent",
    "سوكس_ملف_معلومات_عينة_معدل": "sox.file_info.sample_rate",
    "سوكس_ملف_معلومات_فاليدات_اوتبوت_ملف": "sox.file_info.validate_output_file",
    "سوكس_ملف_معلومات_فاليدات_ينبوت_ملف": "sox.file_info.validate_input_file",
    "سوكس_ملف_معلومات_فاليدات_ينبوت_ملف_قائمة": "sox.file_info.validate_input_file_list",
    "سوكس_ملف_معلومات_كومينتس": "sox.file_info.comments",
    "سوكس_ملف_معلومات_معلومات": "sox.file_info.info",
    "سوكس_ملف_معلومات_ملف_نوع": "sox.file_info.file_type",
    "سوكس_ملف_معلومات_ملف_يكستينسيون": "sox.file_info.file_extension",
    "سوكس_ملف_معلومات_نوم_سامبليس": "sox.file_info.num_samples",
    "سوكس_ملف_معلومات_ينكودينج": "sox.file_info.encoding",
}

SOX_CONSTS = {
    "سوكس_NO_SOX": "sox.NO_SOX",
    "سوكس_كور_NO_SOX": "sox.core.NO_SOX",
}

IMPORT_MODULES = ['sox', 'sox.combine', 'sox.core', 'sox.file_info', 'sox.transform']
IMPORT_CHECK = r"(?<![\w.])(?:sox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOX_HELP = [
    "# sox - مكتبة sox للغة APL",
]

_SOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOX_CONSTS:
        return SOX_CONSTS[word]
    if word in SOX_FUNCS:
        return SOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOX_TOKEN.sub(_sox_replace, text)
