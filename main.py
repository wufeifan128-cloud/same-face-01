"""One Formula, Same Face 参赛入口，1000 字符内公式文本。"""
from pathlib import Path

# 修订：压缩至上限内，锁点/槽位/三场景/质检一个不少。
FORMULA = (
    "SAME FACE — paste verbatim, swap only [slots].\n"
    "FACE LOCK (never reword): Mara Venn, 34, oval face, high cheekbones, "
    "wide-set amber eyes, straight low brows, narrow nose, full lower lip, "
    "mole left cheek, faint scar through right brow, center-parted black "
    "bob to jaw, olive skin, visible pores.\n"
    "STYLE+LIGHT LOCK: matte gouache, dry-brush grain, palette only "
    "indigo/ochre/rust/cream; soft key upper-left 45°, indigo fill, thin "
    "ochre rim on hair's right edge, low contrast, 3200K, no harsh shadow.\n"
    "TEMPLATE: '[FACE]+[STYLE+LIGHT], [scene], [pose=three-quarter, chin "
    "level], [wardrobe=rust coat], [camera=85mm waist-up], same mole/scar, "
    "no text/extra people.'\n"
    "SCENES: 1) Mara shelving jars, dawn bakery, flour on coat. 2) Mara "
    "rowing reed boat in indigo mist, sleeves rolled. 3) Mara fixing "
    "rooftop antenna at dusk, ochre windows below.\n"
    "CHECK (fail=regenerate): mole left/scar right? eye spacing+bob same? "
    "key upper-left, rim ochre? 4 colors only, matte not glossy? 5 "
    "fingers/hand, no text/extra faces?"
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
