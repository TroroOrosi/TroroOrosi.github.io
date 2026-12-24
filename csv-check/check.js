'use strict';

function readCsv(input) {
  const text = input.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n');
  const rows = [];
  let fields = [];
  let field = '';
  let line = 1;
  let rowLine = 1;
  let state = 'start';

  for (let i = 0; i <= text.length; i++) {
    const char = text[i];
    if (state === 'quoted') {
      if (char === '"' && text[i + 1] === '"') {
        field += '"';
        i++;
      } else if (char === '"') {
        state = 'closed';
      } else if (char === undefined) {
        throw new Error(`${rowLine}行目の引用符が閉じていません。`);
      } else {
        field += char;
        if (char === '\n') line++;
      }
    } else if (char === ',' || char === '\n' || char === undefined) {
      fields.push(field.trim());
      field = '';
      state = 'start';
      if (char !== ',') {
        if (fields.length > 1 || fields[0]) rows.push({ line: rowLine, fields });
        fields = [];
        rowLine = ++line;
      }
    } else if (state === 'start' && char === '"') {
      state = 'quoted';
    } else if (char === '"' || state === 'closed') {
      throw new Error(`${line}行目の引用符を確認してください。`);
    } else {
      field += char;
      state = 'plain';
    }
  }
  return rows;
}

function summarize(input) {
  const rows = readCsv(input);
  const header = rows.shift()?.fields;
  if (header?.length !== 3 || header[0] !== 'id' || header[1] !== 'date' || header[2] !== 'amount') {
    throw new Error('最初の行を id,date,amount にしてください。');
  }
  const totals = new Map();
  const accepted = new Set();
  const excluded = [];

  for (const row of rows) {
    const [id, date, amount] = row.fields;
    const parsedDate = new Date(`${date}T00:00:00Z`);
    let reason;
    if (row.fields.length !== 3) reason = '列数が3ではありません';
    else if (!id) reason = 'IDが空欄';
    else if (!date) reason = '日付が空欄';
    else if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !Number.isFinite(+parsedDate) || parsedDate.toISOString().slice(0, 10) !== date) reason = '日付の形式または値が不正';
    else if (!/^-?\d{1,15}$/.test(amount)) reason = '金額は15桁以内の整数で入力';
    else if (accepted.has(id)) reason = 'IDが重複';
    if (reason) {
      excluded.push([row.line, id, reason]);
      continue;
    }
    accepted.add(id);
    const total = totals.get(date) ?? { count: 0, amount: 0n };
    total.count++;
    total.amount += BigInt(amount);
    totals.set(date, total);
  }
  return { totals: [...totals].sort(), excluded, count: accepted.size };
}

if (typeof document !== 'undefined') {
  const input = document.querySelector('#csv');
  const status = document.querySelector('#status');
  const results = document.querySelector('#results');
  const yen = new Intl.NumberFormat('ja-JP');

  function fill(selector, rows) {
    const table = document.querySelector(selector);
    table.replaceChildren();
    for (const values of rows) {
      const row = table.insertRow();
      for (const value of values) row.insertCell().textContent = value;
    }
  }

  function run() {
    results.hidden = true;
    status.classList.remove('error');
    try {
      const report = summarize(input.value);
      fill('#totals', report.totals.map(([date, total]) => [date, total.count, `${yen.format(total.amount)}円`]));
      fill('#excluded', report.excluded);
      status.textContent = `集計 ${report.count}件・除外 ${report.excluded.length}件`;
      results.hidden = false;
    } catch (error) {
      status.textContent = error.message;
      status.classList.add('error');
    }
  }

  document.querySelector('#run').addEventListener('click', run);
  document.querySelector('#reset').addEventListener('click', () => {
    input.value = input.defaultValue;
    run();
  });
  input.addEventListener('input', () => {
    results.hidden = true;
    status.classList.remove('error');
    status.textContent = '';
  });
}
