"""検収。python acceptance.py だけで、合格・差し戻し・人への引き渡しを確かめる。

Claude Code も通信も使わない。一時フォルダーで gate.py を本物のフックと同じ入力で起こす。
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SALES = (HERE / 'sales.csv').read_bytes()
GOOD = 'date,count,amount\n2026-12-22,2,350\n2026-12-23,1,200\n'
BAD = 'date,count,amount\n2026-12-22,3,600\n2026-12-23,1,200\n'  # 重複した A002 を2回足した誤り

sys.stdout.reconfigure(encoding='utf-8')


def stop(root, active=False, session='demo'):
    event = {'session_id': session, 'cwd': str(root), 'hook_event_name': 'Stop', 'stop_hook_active': active}
    env = {**os.environ, 'CLAUDE_PROJECT_DIR': str(root)}
    done = subprocess.run([sys.executable, str(HERE / 'gate.py')], input=json.dumps(event).encode(), capture_output=True, env=env)
    return done.returncode, done.stdout.decode('utf-8'), done.stderr.decode('utf-8')


def project(folder, report, sales=SALES):
    root = Path(folder)
    (root / 'sales.csv').write_bytes(sales)
    if report is not None:
        (root / 'report.csv').write_text(report, encoding='utf-8')
    return root


failed = 0


def expect(name, ok, detail=''):
    global failed
    failed += not ok
    print('合格' if ok else '不合格', name)
    if detail:
        print('      ' + detail.strip().replace('\n', '\n      '))


with tempfile.TemporaryDirectory() as folder:
    root = project(folder, GOOD)
    results = [stop(root), stop(root)]
    expect('正しい集計は、2回とも何も言わずに終われる', results == [(0, '', '')] * 2)

with tempfile.TemporaryDirectory() as folder:
    root = project(folder, BAD)
    code, _, err = stop(root)
    expect('重複を足した集計は止まり、違う日付と行が返る', code == 2 and '報告は3件・600円、元データからは2件・350円' in err and '5行目 A002 IDが重複' in err, err)
    (root / 'report.csv').write_text(GOOD, encoding='utf-8')
    expect('直すと終われる', stop(root, active=True)[0] == 0)

with tempfile.TemporaryDirectory() as folder:
    root = project(folder, BAD)
    codes = [stop(root, active=n > 0)[0] for n in range(4)]
    expect('直らない時は3回で差し戻しをやめ、unresolved.txt に残す', codes == [2, 2, 2, 0] and (root / 'unresolved.txt').exists())
    expect('次の指示では、また1回目から止まる', stop(root)[0] == 2)

with tempfile.TemporaryDirectory() as folder:
    expect('集計をまだ書いていない会話は止めない', stop(project(folder, None)) == (0, '', ''))

with tempfile.TemporaryDirectory() as folder:
    root = project(folder, BAD)
    codes = [stop(root, active=n > 0, session=s)[0] for n in range(4) for s in ('A', 'B')]
    expect('2つのセッションが交互に動いても、それぞれ3回で人へ渡る', codes == [2] * 6 + [0, 0])

with tempfile.TemporaryDirectory() as folder:
    root = project(folder, BAD)
    (root / '.gate').write_text('', encoding='utf-8')  # 回数を書けない状態を作る
    first, (code, out, _) = stop(root), stop(root, active=True)
    expect('照合が故障したら1回だけ止め、次は人へ知らせて終わる', first[0] == 2 and code == 0 and '照合を実行できません' in out)

with tempfile.TemporaryDirectory() as folder:
    code, _, err = stop(project(folder, GOOD, '番号,日付,金額\nA001,2026-12-22,100\n'.encode('cp932')))
    expect('元データの列が変わったら止まる', code == 2 and '1行目を id,date,amount' in err, err)

sys.exit(bool(failed))
