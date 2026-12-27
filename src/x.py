"""実験の枠。文は t で受け取る。"""
def sql(t): return f'''<div class="x" id="x-sql"><h3>{t['h']}</h3>
''' + "".join(f'<label class="rg"><i>{n}</i><input type="range" name="{n}" min="0" max="15" value="{v}" aria-label="{n}"><output>{v}</output></label>' for n, v in (("a", 1), ("b", 1), ("c", 2))) + f'''
<table class="tb"><tr><td>{t['g']}</td><td><code data-e="g">1 &amp; (1 | 2)</code></td><td class="n"><b data-v="g">1</b></td></tr>
<tr><td>{t['o']}</td><td><code data-e="o">1 &amp; 1 | 2</code></td><td class="n"><b data-v="o">3</b></td></tr></table>
<p class="res" aria-live="polite"></p></div>'''
def code(h, src, out, outh): return f'<div class="x"><h3>{h}</h3><pre>{src}</pre><p>{outh}</p><pre>{out}</pre></div>'
