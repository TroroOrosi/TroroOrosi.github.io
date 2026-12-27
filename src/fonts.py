"""頁に出る字だけの字形を作る。文を直して新しい漢字が増えたら、build.py の後にもう一度動かす。
要る物：pip install fonttools brotli。元の字形（BIZ UDP明朝／BIZ UDPゴシック、SIL OFL 1.1）は
https://github.com/googlefonts/morisawa-biz-ud-mincho と morisawa-biz-ud-gothic から取り、src/fonts/ に置く。"""
import pathlib, re, string
from fontTools import subset
S = pathlib.Path(__file__).parent; A = S.parent / "assets"; (A / "fonts").mkdir(parents=True, exist_ok=True)
kana = "".join(map(chr, range(0x3040, 0x3100))) + "ＡＩ：（）？！％"
text = "".join(p.read_text("utf-8") for p in [S.parent / "index.html", S.parent / "en/index.html", S / "errata.js"]) + string.printable + kana + "“”‘’…、。「」『』・ー〜"
head = string.printable + "".join("".join(re.findall(r"<h[12][^>]*>(.*?)</h[12]>", p.read_text("utf-8"), re.S)) for p in [S.parent / "index.html", S.parent / "en/index.html"])
for src, dst in (("BIZUDPMincho-Regular", "mincho-400"), ("BIZUDPMincho-Bold", "mincho-700"), ("BIZUDPGothic-Regular", "gothic-400"), ("BIZUDPGothic-Bold", "gothic-700")):
    f = S / "fonts" / (src + ".ttf")
    if not f.exists(): print("無い", f); continue
    o = subset.Options(); o.flavor = "woff2"; o.drop_tables += ["meta"]
    t = subset.load_font(str(f), o); s = subset.Subsetter(o); s.populate(text=head if dst == "mincho-700" else text); s.subset(t)
    out = A / "fonts" / (dst + ".woff2"); subset.save_font(t, str(out), o)
    miss = {c for c in text if ord(c) > 32 and ord(c) not in t.getBestCmap()}
    print(out.name, out.stat().st_size, "字形が無い:", "".join(sorted(miss)))
