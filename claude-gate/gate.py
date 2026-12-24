"""Claude Code の Stop フック。集計が元データと合わない間は、応答を終わらせずに直させる。

AI は呼ばない。sales.csv から日別の件数と合計を計算し直し、AI が書いた report.csv と比べる。
  合う      終了コード 0。そのまま終わる
  合わない  終了コード 2。違う日付と、除くべき行を Claude に返して続けさせる
  同じ作業で 3 回返しても合わない  止めるのをやめ、unresolved.txt に残して人へ渡す

Python 3.10 以上。追加の部品は要らない。
"""
import csv
import io
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

LIMIT = 3


def read_rows(path, header):
    raw = path.read_bytes()
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = raw.decode('cp932')  # Windows の Excel が書く CSV
    reader = csv.reader(io.StringIO(text, newline=''), strict=True)
    if [cell.strip() for cell in next(reader, [])] != header:
        raise ValueError(f'{path.name} の1行目を {",".join(header)} にしてください')
    return [(reader.line_num, [cell.strip() for cell in row]) for row in reader if any(row)]


def valid_date(text):
    try:
        return date.fromisoformat(text).isoformat() == text
    except ValueError:
        return False


def recompute(path):
    totals, seen, excluded = {}, set(), []
    for line, row in read_rows(path, ['id', 'date', 'amount']):
        if len(row) != 3:
            excluded.append((line, row[0], '列数が3ではない'))
            continue
        key, day, amount = row
        if not key:
            reason = 'IDが空欄'
        elif not day:
            reason = '日付が空欄'
        elif not valid_date(day):
            reason = '日付が不正'
        elif not re.fullmatch(r'-?[0-9]+', amount):
            reason = '金額が整数ではない'
        elif key in seen:
            reason = 'IDが重複'
        else:
            seen.add(key)
            count, total = totals.get(day, (0, 0))
            totals[day] = (count + 1, total + int(amount))
            continue
        excluded.append((line, key, reason))
    return totals, excluded


def read_report(path):
    report = {}
    for line, row in read_rows(path, ['date', 'count', 'amount']):
        if len(row) != 3 or not all(re.fullmatch(r'-?[0-9]+', cell) for cell in row[1:]):
            raise ValueError(f'{path.name} の{line}行目は、日付・件数・合計（整数）の3列にしてください')
        if row[0] in report:
            raise ValueError(f'{path.name} に {row[0]} が2回あります')
        report[row[0]] = (int(row[1]), int(row[2]))
    return report


def check(root):
    """合わない所を文の一覧で返す。空なら合格。"""
    try:
        expected, excluded = recompute(root / 'sales.csv')
        actual = read_report(root / 'report.csv')
    except (OSError, ValueError, csv.Error) as exc:
        return [str(exc)]

    def show(value):
        return f'{value[0]}件・{value[1]}円' if value else 'なし'

    problems = [
        f'{day or "(日付空欄)"}: 報告は{show(actual.get(day))}、元データからは{show(expected.get(day))}'
        for day in sorted(expected.keys() | actual.keys())
        if actual.get(day) != expected.get(day)
    ]
    if problems:
        problems += [f'集計から除く行: sales.csv {line}行目 {key or "(IDなし)"} {reason}' for line, key, reason in excluded]
    return problems


def hand_over(message):
    print(json.dumps({'systemMessage': message}, ensure_ascii=False))
    return 0


def main(event):
    root = Path(os.environ.get('CLAUDE_PROJECT_DIR') or event['cwd'])
    if not (root / 'report.csv').exists():
        return 0  # まだ集計していない会話や、確認の質問は止めない
    session = re.sub(r'[^0-9A-Za-z_-]', '_', event['session_id'])
    state_file, unresolved = root / '.gate' / session, root / 'unresolved.txt'

    problems = check(root)
    if not problems:
        state_file.unlink(missing_ok=True)
        unresolved.unlink(missing_ok=True)
        return 0

    # 新しい指示の後の最初の停止（stop_hook_active が偽）は、1回目から数え直す
    again = event.get('stop_hook_active') and state_file.exists()
    blocked = int(state_file.read_text()) if again else 0
    message = '\n'.join(problems)

    if blocked >= LIMIT:
        unresolved.write_text(message + '\n', encoding='utf-8')
        state_file.unlink()
        return hand_over(f'照合が{LIMIT}回合わないため、人の確認へ渡します。unresolved.txt を見てください。\n{message}')

    state_file.parent.mkdir(exist_ok=True)
    state_file.write_text(str(blocked + 1))
    print(f'report.csv が sales.csv と合いません（{blocked + 1}/{LIMIT}回目）。sales.csv は変えずに report.csv を直し、直せない時は理由を伝えてください。\n{message}', file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    event = {}
    try:
        event = json.loads(sys.stdin.buffer.read())
        code = main(event)
    except Exception as exc:  # 照合そのものの故障。素通りさせず、差し戻しは1回だけにする
        failure = f'照合を実行できません。人の確認が要ります: {type(exc).__name__}: {exc}'
        if event.get('stop_hook_active'):
            code = hand_over(failure)
        else:
            print(failure, file=sys.stderr)
            code = 2
    sys.exit(code)
