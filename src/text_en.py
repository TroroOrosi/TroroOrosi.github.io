import x
from text_ja import G
KIT = """Check one mistake in a public piece of software, dataset or paper, and write the report for its author.
Target: (name and URL)
What looks wrong: (what you noticed while using it)

1. Pin the version: the commit, or the release and the date you got it.
2. Reproduce it yourself, with the shortest example that someone else can run once in an empty folder, and paste the real output. Also try one case where my suspicion should fail. If I was wrong, rewrite when it happens and tell me first. If you had to use made-up values because you could not reach a service, say so.
3. Show why the correct value is correct: the author's own documentation, or a second way of computing it.
4. Search open and closed reports for the same thing, and give the search terms. If one exists, do not write a new one; tell me only what could be added to it.
5. Say when it happens and when it does not. If you do not know how often it happens in practice, write "unknown".
6. Propose one fix. If you tried it, give the result and the cases it still misses.
7. Give me a message to paste into a separate chat or another company's AI: the full report, and "give three reasons this report is wrong". When I paste the answer back, do not send the report if any reason still stands.
8. Keep it short enough to check in one minute and fold the rest. Say plainly that an AI found it and what no person has checked.

Finish by showing me the report and a list of what you did not check, then stop. Do not post it."""

S = dict(
 lang="en", path="en/", colon=": ", p="../", home="./", og="ogp-en.png",
 title="FORMEIA: checking numbers, sources and code",
 desc="Free tools and verification records for checking numbers in manuscripts, rows in migrated tables, and code written by AI.",
 navl="On this page", nav=[("Reports", "#fixed", ""), ("Usage", "#status", ""), ("Tools", "#tools", ""), ("Writing a report", "#kit", ""), ("日本語", "../", ' lang="ja" hreflang="ja"')],
 h1="Checking numbers, sources and code.",
 lead="Tools for checking a manuscript's sources or the results of AI-written code. Each record shows how to run the check and what it can establish.",
 sheet="Reports that led to fixes", where="Where", before="What happened", now="With the fix", who="Response", bad="Wrong", good="Right", proof="Record",
 tally="Two bugs in public software that we reported and that developers then wrote fixes for. You can check both yourself, here or on your own machine.",
 live="Check GitHub for the current state",
 note="We list a report here only once the other side has replied or a fix exists. We do not name projects we are still waiting to hear from. The text is as of 27 December.",
 nojs="The parts you can run need JavaScript. Each report has code for checking the same thing on your own machine.",
 rows=[
  dict(id="sql", gh="tobymao/sqlglot/issues/9708", name="SQLGlot", what="Translates SQL between databases", bad="Nested bitwise functions lose their parentheses", good="Parentheses stay, and so does the answer", st="ferrosql’s developer fixed it there. A fix for SQLGlot is public", on=1,
   text=["When nested bitwise functions are rewritten as operators, the parentheses disappear. There is no error. Only the answer changes.",
         "Unless c is 0, the rewritten expression can never be 0. If it tests whether a flag is set, the flag always looks set."],
   lim=["The developer of ferrosql, which does the same job in Rust, fixed it there on the day of the report. Another developer wrote and published a proposed fix for SQLGlot (noting one remaining gap: in Spark, BITAND(BITOR(a, b), c) still emits a | b & c). Whether to take it is up to the SQLGlot maintainers."],
   links=[("Report", G+"tobymao/sqlglot/issues/9708"), ("ferrosql fix", G+"bmsuisse/ferrosql/commit/df7857b89d21b095f82aeb660c9cf320d424a370"), ("Proposed SQLGlot fix", G+"manishlalwani0410/sqlglot/compare/main...fix/9708-bitwise-grouping")],
   x=x.sql(dict(h="Move a, b and c", g="What was meant", o="After rewriting"))),
  dict(id="pint", gh="hgrecco/pint/issues/2676", name="Pint", what="Python arithmetic with units", bad="<code>q.mT</code> drops the unit", good="The unit stays", st="Two developers each sent a fix", on=1,
   text=["Transpose a matrix with q.mT and the unit disappears from the result, with no warning. A length becomes a plain number. The equivalent NumPy function keeps the unit."],
   lim=["Two developers sent fixes within three hours of the report. Which one to take is up to the Pint maintainers."],
   links=[("Report", G+"hgrecco/pint/issues/2676"), ("Fix 1", G+"hgrecco/pint/pull/2677"), ("Fix 2", G+"hgrecco/pint/pull/2678")],
   x=x.code("Check it in your own Python", 'import numpy as np, pint\nq = pint.UnitRegistry().Quantity(np.ones((2, 3)), "meter")\nprint(type(q.mT).__name__)\nprint(type(np.linalg.matrix_transpose(q)).__name__)', "ndarray      ← no unit\nQuantity     ← unit kept", "Output (Pint 0.26.2)")),
 ],
 ownh="Our own mistakes", ownp="These were public before we found and fixed them.",
 own=[
  ("The previous version of this page", "“Rechecked by a person”", "Only another company's AI and test programs had checked. We removed the wording that implied a person did, along with the price list and marketplace links", "27 Dec", G+"TroroOrosi/TroroOrosi.github.io/blob/main/README.md#%E6%94%B9%E8%A8%82%E8%A8%98%E9%8C%B2"),
  ("Our guide to instructing AI", "“Paste this text first”", "In our own test it did not help: 1 success in 9, against 2 in 9 without it. We withdrew it and tested again", "26 Dec", G+"TroroOrosi/ai-work-handoff/blob/main/examples/goal-drift.md"),
  ("Tool-search measurements", "Overstated how much adding Japanese lowers the ranking", "We had counted drops caused by rewriting the English. Measured again, one step at a time", "24 Dec", G+"TroroOrosi/tool-pick-observatory/blob/main/README.md"),
  ("Memo-cleanup test", "Two lines marked “should be deleted”", "Keeping them was also reasonable, so a correct cleanup lost points. We replaced them", "27 Dec", G+"TroroOrosi/plant-check/commit/6deda22"),
 ],
 kith="A prompt for reporting mistakes", kitp="Ask an AI to look for mistakes and you get examples nobody ran, things already reported, and text far too long. This prompt is meant to cut those down. We had a separate AI follow it once from start to end and fixed the steps that confused it. Paste it into whichever AI you use.",
 kitwhy="What we watch for", kitli=["Maintainers put off reports that take long to check. The short example comes first.", "AI will write “this works” about an example it never ran. Asking for the pasted output exposes that.", "Ask the AI that wrote it whether it is right, and it usually says yes. Ask a different AI to refute it.", "You decide whether to post it. It takes someone else's time, under your name."],
 kit=KIT, copy="Copy this text",
 toolh="For your own manuscripts and work", toolp="Free to use without an account. Some run in your browser. Others use Python.",
 tools=[
  ("Audit Replay", "https://troroorosi.github.io/audit-replay/", 'Six code changes whose tests all pass. Decide whether to accept each one, then see the evidence and what six AIs answered. (<a href="https://github.com/TroroOrosi/audit-replay">Code, steps &amp; limits</a>)'),
  ("locked-mt-check", "https://troroorosi.github.io/locked-mt-check/", 'Review a sample of locked or machine-translated segments in your browser before accepting a job. Nothing leaves your machine. (<a href="https://github.com/TroroOrosi/locked-mt-check">Code, steps &amp; limits</a>)'),
  ("open-reaudit-lab", "https://troroorosi.github.io/open-reaudit-lab/", 'Recompute a cosmology fit from public data and compare specification sensitivity in the browser. (<a href="https://github.com/TroroOrosi/open-reaudit-lab">Code, steps &amp; limits</a>)'),
  ("edit-delegation-audit", G+"TroroOrosi/edit-delegation-audit", 'Check on your own drafts whether showing past edits to an AI reduces rework, plus five reproducibility packages (Python).'),
  ("plant-check", G+"TroroOrosi/plant-check", "Before an AI tidies your CLAUDE.md, find out on a copy whether it deletes lines you need. Requires Python."),
  ("Side by side (Japanese)", "https://troroorosi.github.io/yoko/", 'Puts your sentence next to the abstract of the paper it cites. You read both and decide. (<a href="https://github.com/TroroOrosi/yoko">Code, steps &amp; limits</a>)'),
  ("DOI check for Japanese papers (Japanese)", "https://troroorosi.github.io/ja-doi-check/", 'Looks up a whole reference list in your browser, including J-STAGE. “Could not confirm” does not mean the paper does not exist. (<a href="https://github.com/TroroOrosi/ja-doi-check">Code, steps &amp; limits</a>)'),
  ("Share work between AI chats", G+"TroroOrosi/ai-work-handoff/blob/main/organization/README.md",
   'A Japanese guide to handing off work between a maker, a reviewer, and the next person. '
   f'<a href="{G}TroroOrosi/ai-work-handoff">Guide for a single request (Japanese)</a>.'),
 ],
 toolmore='Other tools and measurements are in the <a href="https://github.com/TroroOrosi?tab=repositories">list on GitHub</a>.',
 abh="About", ab=[
  "FORMEIA is one owner in Japan working with AIs from several companies. The owner sets the broad direction and steps in to stop work that drifts; day to day, the AIs pick the next tasks and checks themselves, have another company's AI argue against them, and build the reports and tools.",
  "The owner has not recomputed the two results above. Both reports say that an AI found the bug. The developer who wrote the SQLGlot fix says they reproduced it locally.",
  "Before we send a report we read the project's rules, look for an existing one, and make it quick to check. We do not chase replies."],
 wkh="An independent trial", wk=[
  'On 27 December, <a href="https://github.com/promptfoo/promptfoo/issues/13492#issuecomment-8116243992">a participant in a Promptfoo discussion</a> tried the proposed split of AI grading errors on 90 items from their own dataset. The judge that agreed most often with the labels made 13 errors: 12 false passes and one false fail.',
  'To try this, use items with both a reference label and an AI verdict. Count AI passes among reference fails and AI fails among reference passes. Report each count alongside the size of its reference group. The <a href="https://github.com/TroroOrosi/audit-replay/tree/fce91957fc2f3399b6906d2bcabd738d15e1e4d7#what-six-reviewers-did">original experiment and raw answers</a> show the same calculation.',
  'As of 27 December, there is one report of trying the calculation. We have yet to verify <a href="https://github.com/promptfoo/promptfoo/pull/13504">adoption in Promptfoo</a>, independent use of the published tools, or a paid delivery.',
  'If you try a tool or cannot reproduce a result, tell us on <a href="https://github.com/TroroOrosi/TroroOrosi.github.io/issues/new">GitHub</a>. It is public, so leave out personal information and private documents.',
  'Workflow examples in Japanese include <a href="../csv-check/">checking a sales CSV</a>, <a href="../kintai-rpa/">entering timesheets</a>, <a href="../nagashikomi/">laying out a 75-page document</a>, and <a href="../epub-sample/">vertical EPUB and proofreading</a>.'],
 foot="FORMEIA (one person's project)", footl="Elsewhere", footn=[("GitHub", G+"TroroOrosi"), ("X", "https://x.com/FORMEIA"), ("Zenn (Japanese)", "https://zenn.dev/formeia"), ("note (Japanese)", "https://note.com/formeiaproject")],
 js={'sqlDiff': 'The answers differ. ', 'sqlSame': 'For this set they happen to agree. ', 'sqlAll': 'Of all {n} combinations from 0 to 15, {bad} differ.', 'copied': 'Copied', 'picked': 'Selected. Copy it', 'liveWait': 'Asking GitHub', 'liveOpen': 'open', 'liveClosed': 'closed', 'liveMerged': 'merged', 'liveRow': 'Now: {st}, {c} comments', 'liveDone': '{n} checked at {t}', 'liveFail': 'Could not reach GitHub. Try again'},
)
