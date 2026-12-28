"""مولّد تلقائياً — مكتبة life3d_rgb لـ APL.

مكتبة life3d_rgb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية life3d_rgb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIFE3D_RGB_FUNCS = {
    "مكتبة_ديث_سويتش_إنشاء_جيف_بعد_يكستينكتيون": "life3d_rgb.death_switch.create_gif_after_extinction",
    "مكتبة_ديث_سويتش_احذف_فيليس": "life3d_rgb.death_switch.delete_files",
    "مكتبة_ديث_سويتش_بويلد_جيف": "life3d_rgb.death_switch.build_gif",
    "مكتبة_ديث_سويتش_قائمة_ستيب_فراميس": "life3d_rgb.death_switch.list_step_frames",
    "مكتبة_ديث_سويتش_هاندل_يكستينكتيون_كلينوب": "life3d_rgb.death_switch.handle_extinction_cleanup",
    "مكتبة_فيسواليز_ريندير_شريحة_جريد": "life3d_rgb.visualize.render_slice_grid",
    "مكتبة_فيسواليز_ريندير_فوكسيلس": "life3d_rgb.visualize.render_voxels",
    "مكتبة_كلي_إنشاء_جيف": "life3d_rgb.cli.create_gif",
    "مكتبة_كلي_احذف_فراميس": "life3d_rgb.cli.delete_frames",
    "مكتبة_كلي_جلب_ستيب_فراميس": "life3d_rgb.cli.get_step_frames",
    "مكتبة_كلي_حمّل_بريسيت": "life3d_rgb.cli.load_preset",
    "مكتبة_كلي_شغّل_سيم": "life3d_rgb.cli.run_sim",
    "مكتبة_كلي_مين": "life3d_rgb.cli.main",
    "مكتبة_كلي_هاش_اليف": "life3d_rgb.cli.hash_alive",
    "مكتبة_وي_اب": "life3d_rgb.ui.App",
    "مكتبة_وي_اب_شغّل": "life3d_rgb.ui.App.run",
    "مكتبة_وي_سكرولابل_فرام": "life3d_rgb.ui.ScrollableFrame",
    "مكتبة_وي_سكرولابل_فرام_جلب_فرام": "life3d_rgb.ui.ScrollableFrame.get_frame",
    "مكتبة_وي_سيد_ماناجير": "life3d_rgb.ui.SeedManager",
    "مكتبة_وي_سيد_ماناجير_أضف_سيد": "life3d_rgb.ui.SeedManager.add_seed",
    "مكتبة_وي_سيد_ماناجير_امسح_كل": "life3d_rgb.ui.SeedManager.clear_all",
    "مكتبة_وي_سيد_ماناجير_ديل_سيليكتيد": "life3d_rgb.ui.SeedManager.del_selected",
    "مكتبة_وي_سيد_ماناجير_راندوميز_سيدس": "life3d_rgb.ui.SeedManager.randomize_seeds",
    "مكتبة_وي_مين": "life3d_rgb.ui.main",
    "مكتبة_وي_مين_مين": "life3d_rgb.ui_main.main",
    "مكتبة_وي_ينتيجير_ينتري": "life3d_rgb.ui.IntegerEntry",
    "مكتبة_ينجين_ليف_3_DRGB": "life3d_rgb.engine.Life3DRGB",
    "مكتبة_ينجين_ليف_3_DRGB_ستيب": "life3d_rgb.engine.Life3DRGB.step",
    "مكتبة_ينجين_ليف_3_DRGB_ضبط_ستيدي_حالة_ثريشولد": "life3d_rgb.engine.Life3DRGB.set_steady_state_threshold",
    "مكتبة_ينجين_ليف_3_DRGB_هل_ستيدي_حالة": "life3d_rgb.engine.Life3DRGB.is_steady_state",
    "مكتبة_ينجين_ليف_3_DRGB_هل_يكستينكت": "life3d_rgb.engine.Life3DRGB.is_extinct",
}

LIFE3D_RGB_CONSTS = {
}

IMPORT_MODULES = ['life3d_rgb', 'life3d_rgb.cli', 'life3d_rgb.death_switch', 'life3d_rgb.engine', 'life3d_rgb.ui', 'life3d_rgb.ui_main', 'life3d_rgb.visualize']
IMPORT_CHECK = r"(?<![\w.])(?:life3d_rgb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIFE3D_RGB_HELP = [
    "# life3d_rgb - مكتبة life3d_rgb للغة APL",
]

_LIFE3D_RGB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _life3d_rgb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIFE3D_RGB_CONSTS:
        return LIFE3D_RGB_CONSTS[word]
    if word in LIFE3D_RGB_FUNCS:
        return LIFE3D_RGB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIFE3D_RGB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIFE3D_RGB_TOKEN.sub(_life3d_rgb_replace, text)
