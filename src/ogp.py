"""共有した時に出る絵（1200×630）を作る。要る物は Pillow と BIZ UD の字形。"""
import os
import pathlib
from PIL import Image, ImageDraw, ImageFont
S = pathlib.Path(__file__).parent; O = S.parent
INK, RED, SUB = "#161616", "#c1121f", "#5a5a5a"
WINDOWS_FONTS = {
    "BIZUDPGothic-Regular": ("BIZ-UDGothicR.ttc", 1),
    "BIZUDPGothic-Bold": ("BIZ-UDGothicB.ttc", 1),
    "BIZUDPMincho-Regular": ("BIZ-UDMinchoM.ttc", 1),
    "BIZUDPMincho-Bold": ("BIZ-UDMinchoM.ttc", 1),
}


def F(name, size):
    source = S / "fonts" / (name + ".ttf")
    if source.is_file():
        return ImageFont.truetype(str(source), size)
    filename, index = WINDOWS_FONTS[name]
    source = pathlib.Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / filename
    return ImageFont.truetype(str(source), size, index=index)


def make(name, head, rows, labels):
    im = Image.new("RGB", (1200, 630), "white"); d = ImageDraw.Draw(im); x = 72
    d.text((x, 52), "FORMEIA", INK, F("BIZUDPGothic-Bold", 26))
    y = 112
    for h in head: d.text((x, y), h, INK, F("BIZUDPMincho-Bold", 54)); y += 74
    y = 330; g, gb, m = F("BIZUDPGothic-Regular", 26), F("BIZUDPGothic-Bold", 22), F("BIZUDPMincho-Regular", 30)
    d.line((x, y, 1128, y), INK, 3)
    for cx, l, c in zip((x, 400, 780), labels, (INK, INK, INK)): d.text((cx, y + 13), l, c, gb)
    y += 52; d.line((x, y, 1128, y), INK, 1)
    for i, (a, b, c) in enumerate(rows):
        yy = y + 16 + i * 62
        if i: d.line((x, yy - 14, 1128, yy - 14), "#c9c9c9", 1)
        d.text((x, yy + 2), a, INK, F("BIZUDPGothic-Bold", 26)); d.text((400, yy), b, INK, m); d.text((780, yy), c, INK, m)
    d.line((x, y + 16 + 3 * 62 - 8, 1128, y + 16 + 3 * 62 - 8), INK, 3)
    im.save(O / name, optimize=True)


make("ogp.png", ["数字と出典とコードが、", "合っているかを確かめます。"],
     [("原稿", "本文の数字と、元の資料", "食い違いの一覧"), ("データ", "移す前と、移した後", "件数と中身の差"), ("コード", "AIが書いた計算", "外れる例を探す")], ("対象", "比べる物", "確かめる事"))
make("ogp-en.png", ["Checking numbers, sources", "and code."],
     [("Manuscript", "Text and its sources", "List of mismatches"), ("Data", "Before and after", "What changed"), ("Code", "Written by an AI", "Cases that break it")], ("What", "Compared", "You get"))
print("ok")
