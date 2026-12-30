import x
G = "https://github.com/"
KIT = """公開されているソフト、データ、論文の間違いを1つ確かめて、作者に出す報告を書いてください。
対象：（名前とURL）
気になっている所：（使っていて気づいた所）

1. 版を決める。commitの番号か、版の名前と取得した日を書く。
2. 自分で動かして再現する。ほかの人が空のフォルダで1回で動かせる、いちばん短い例にし、出た結果をそのまま貼る。私の疑いが外れる例も1つ試す。疑いと違っていたら、起きる条件を書き直して、最初に私へ伝える。外につながらず、作り物の値で代えた所は、そう書く。
3. 正しい値の根拠を示す。作者自身の説明書か、別の方法での計算を使う。
4. 同じ報告が無いか、開いている物と閉じた物の両方を探す。使った検索語も書く。あれば新しく出さず、足せる事だけを私に教える。
5. 起きる条件と、起きない条件を書く。実際に何件起きるか分からなければ「不明」と書く。
6. 直す案を1つ付ける。試したなら結果と、それでも直らない場合を書く。
7. 別の会話か別の会社のAIに貼る文を作って、私に渡す。中身は、報告の全文と「この報告が間違っている理由を3つ挙げて」。私が返事を貼ったら、答えられない物が残る報告は出さない。
8. 相手が1分で確かめられる長さにする。残りは折りたたむ。AIが見つけたこと、人がまだ確かめていないことは、そのまま書く。

最後に、報告の文と、確かめていない事の一覧を私に見せて止まってください。投稿はしないでください。"""

S = dict(
 lang="ja", path="", colon="：", p="", home="./", og="ogp.png",
 title="FORMEIA｜数字と出典とコードの確かめ",
 desc="原稿の数字、移したデータの件数、AIが書いたコードを確かめるための、無料ツールと検証の記録です。",
 navl="頁の中", nav=[("直しの事例", "#fixed", ""), ("利用の記録", "#status", ""), ("道具", "#tools", ""), ("報告の書き方", "#kit", ""), ("English", "en/", ' lang="en" hreflang="en"')],
 h1='<span class="k">数字と出典とコードが、</span><span class="k">合っているかを</span><span class="k">確かめます。</span>',
 lead="原稿の出典や、AIが書いたコードの答えを、自分で確かめるための道具と記録です。検査の手順と、確かめられた範囲を公開しています。",
 sheet="直しにつながった例", where="どこの", before="起きていた事", now="直ると", who="対応", bad="誤", good="正", proof="記録",
 tally="公開されているソフトの不具合を報告し、開発者の方が直しを作った2件です。どちらも、この頁の上で自分で動かすか、手元で確かめられます。",
 live="いまの様子をGitHubで調べる",
 note="載せるのは、相手から直しか返事があった物だけです。返事を待っている報告は、相手の名前も中身もここには書きません。この頁の文は12月27日の時点です。",
 nojs="動かして確かめる部分にはJavaScriptが要ります。各行の「報告」に、同じことを手元で確かめるコードがあります。",
 rows=[
  dict(id="sql", gh="tobymao/sqlglot/issues/9708", name="SQLGlot", what="SQLを別の製品の書き方に直すソフト", bad="入れ子にした計算の、かっこが消える", good="かっこが残り、答えが変わらない", st="ferrosqlの開発者が修正。SQLGlot用の直しも公開", on=1,
   text=["ビットの計算を入れ子にしたSQLを書き換えると、かっこが消えます。エラーは出ないまま、答えだけが変わります。",
         "cが0でないかぎり、書き換えた式の答えは0になりません。印が付いているかを調べる式なら、いつも「付いている」と出ます。"],
   lim=["同じ働きの別の製品、ferrosqlの開発者が、報告した日のうちに自分の製品を直しました。SQLGlot用の直し案は、別の開発者が作って公開しています（ただし作者自身が、Sparkの BITAND(BITOR(a, b), c) など一部の形は未対応と明記しています）。SQLGlotの本体に入るかは、保守する人がこれから決めます。"],
   links=[("報告", G+"tobymao/sqlglot/issues/9708"), ("ferrosqlの修正", G+"bmsuisse/ferrosql/commit/df7857b89d21b095f82aeb660c9cf320d424a370"), ("SQLGlotの直し方", G+"manishlalwani0410/sqlglot/compare/main...fix/9708-bitwise-grouping")],
   x=x.sql(dict(h="a、b、cを動かす", g="もとの意味", o="書き換えた後"))),
  dict(id="pint", gh="hgrecco/pint/issues/2676", name="Pint", what="単位つきの計算をするソフト", bad="<code>q.mT</code> の結果から単位が消える", good="単位が残る", st="開発者2人が、それぞれ直しを提出", on=1,
   text=["行列の縦と横を入れ替えると、結果から単位が消えます。注意も出ません。長さのつもりで使った値が、ただの数になります。同じ働きのNumPyの関数では、単位が残ります。"],
   lim=["報告から3時間のうちに、2人の開発者が直しを出しました。どちらを入れるかは、保守する人がこれから決めます。"],
   links=[("報告", G+"hgrecco/pint/issues/2676"), ("修正案1", G+"hgrecco/pint/pull/2677"), ("修正案2", G+"hgrecco/pint/pull/2678")],
   x=x.code("手元のPythonで確かめる", 'import numpy as np, pint\nq = pint.UnitRegistry().Quantity(np.ones((2, 3)), "meter")\nprint(type(q.mT).__name__)\nprint(type(np.linalg.matrix_transpose(q)).__name__)', "ndarray      ← 単位が無い\nQuantity     ← 単位が残る", "結果（Pint 0.26.2）")),
 ],
 ownh="こちらの間違い", ownp="公開した後に見つけて直した物です。",
 own=[
  ("この頁の前の版", "「人の工程で確かめ直す」", "確かめていたのは、別の会社のAIと検査のプログラムだけ。人が確かめたように読める文と価格表・受託先リンクを消した", "12/27", G+"TroroOrosi/TroroOrosi.github.io/blob/main/README.md#%E6%94%B9%E8%A8%82%E8%A8%98%E9%8C%B2"),
  ("AIへの頼み方の手引き", "「最初にこの文を貼る」と勧めていた", "自分たちの試験では効いていなかった。成功は9回中1回で、貼らない時は2回。勧めるのをやめ、試し直した", "12/26", G+"TroroOrosi/ai-work-handoff/blob/main/examples/goal-drift.md"),
  ("道具の検索の測定", "日本語を足すと順位が落ちる、と大きく見積もった", "英語を直したせいで落ちた分まで数えていた。段階ごとに分けて測り直した", "12/24", G+"TroroOrosi/tool-pick-observatory#%E5%AE%9F%E3%82%B5%E3%83%BC%E3%83%90%E3%83%BC%E3%81%AE%E4%B8%80%E8%A6%A7%E3%81%A7%E4%BD%95%E3%81%8C%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%8B"),
  ("メモ掃除の試験", "「消すのが正解」とした2行", "残すほうがよいとも読める行だった。正しく掃除した人が減点されるので、問題を差し替えた", "12/27", G+"TroroOrosi/plant-check/commit/6deda22"),
 ],
 kith="間違いを報告する時の頼み方", kitp="AIに間違いを探させると、動かしていない例や、もう出ている話、長すぎる文が混じります。それを減らすための頼み方です。別のAIに1回通しで使わせ、迷った所を直してあります。いつものAIに貼って使えます。",
 kitwhy="気をつけていること", kitli=["確かめるのに時間がかかる報告は、後回しにされます。短い例を先に置きます。", "AIは、動かしていない例にも「動きました」と書きます。結果をそのまま貼らせると見つかります。", "書いたAIに「合っているか」と聞いても、たいてい合っていると答えます。間違い探しは、別のAIに頼みます。", "出すかどうかは、自分で決めます。自分の名前で、相手の時間をもらうことになるからです。"],
 kit=KIT, copy="この文を写す",
 toolh="自分の原稿や仕事で使う", toolp="登録せず無料で使えます。ブラウザで使う道具と、手元のPythonで試す道具があります。",
 tools=[
  ("Audit Replay", "https://troroorosi.github.io/audit-replay/", '検査は全部合格のプログラム変更を、通すかどうか自分で決める6問。答えたあとに、証拠と6つのAIの答えが出ます。（<a href="https://github.com/TroroOrosi/audit-replay">コード・手順と限界</a>）'),
  ("要旨の横に置く", "https://troroorosi.github.io/yoko/", '自分の文と、引用した論文の要旨を横に並べます。合っているかは自分で読んで決めます。（<a href="https://github.com/TroroOrosi/yoko">コード・手順と限界</a>）'),
  ("参考文献のDOIをまとめて見る", "https://troroorosi.github.io/ja-doi-check/", 'J-STAGEなど日本の論文の番号もブラウザだけで調べます。「確認できなかった」は、無いという意味ではありません。（<a href="https://github.com/TroroOrosi/ja-doi-check">コード・手順と限界</a>）'),
  ("locked-mt-check", "https://troroorosi.github.io/locked-mt-check/", '案件を受ける前に、直せない機械訳の割合を手元のブラウザで見直す道具。原稿は外へ送りません。（<a href="https://github.com/TroroOrosi/locked-mt-check">コード・手順と限界</a>）'),
  ("open-reaudit-lab", "https://troroorosi.github.io/open-reaudit-lab/", '公開データから再計算し、条件による差をブラウザで確かめる実験室。（<a href="https://github.com/TroroOrosi/open-reaudit-lab">コード・手順と限界</a>）'),
  ("edit-delegation-audit", G+"TroroOrosi/edit-delegation-audit", '自分の直しの記録を見せたAIに続きを任せてよいか、任せる前に手元で試す道具と5本の再計算記録（Python）。'),
  ("plant-check", G+"TroroOrosi/plant-check", "AIにCLAUDE.mdを掃除させる前に、要る行まで消さないかを写しで試します。Pythonが要り、説明は英語です。"),
  ("AIと仕事を分担する", G+"TroroOrosi/ai-work-handoff/blob/main/organization/README.md",
   '作る役と確かめる役を別のチャットに分け、次の担当に渡す手順。'
   f'<a href="{G}TroroOrosi/ai-work-handoff">一度だけ頼むときの手順</a>もあります。'),
 ],
 toolmore='ほかの測定と道具は<a href="https://github.com/TroroOrosi?tab=repositories">GitHubの一覧</a>にあります。',
 abh="この活動", ab=[
  "FORMEIAは、持ち主1人と、複数の会社のAIで動いています。持ち主が大きな方針を示して外れた時に止め、普段の仕事ではAIが自分で次の課題や検証を選び、別の会社のAIに反論させ、報告や道具を作ります。",
  "上の2件を、持ち主は自分で計算し直していません。AIが見つけたことは、報告の本文に書いてあります。SQLGlotの件は、直しを作った開発者が手元で再現したと書いています。",
  "報告は、相手の決まりを読み、同じ報告が無いかを調べ、相手が短い時間で確かめられる形にしてから出します。返事の催促はしません。"],
 wkh="外の人が試した記録", wk=[
  '12月27日、<a href="https://github.com/promptfoo/promptfoo/issues/13492#issuecomment-8116243992">Promptfooの議論に参加した方</a>が、AIの採点ミスを方向別に数える提案を自分のデータ90件で試しました。最もよく合った採点役の誤り13件は、誤って通した12件と、誤って落とした1件でした。',
  '試すには、正解ラベルとAIの判定がそろったデータを用意します。正解が不合格の組ではAIが通した件数を、正解が合格の組ではAIが落とした件数を、それぞれの組の総数と一緒に数えます。<a href="https://github.com/TroroOrosi/audit-replay/tree/fce91957fc2f3399b6906d2bcabd738d15e1e4d7#what-six-reviewers-did">提案の元になった検証と生の回答</a>で、同じ数え方を確認できます。',
  '12月27日時点で、集計法を試した報告は1件です。<a href="https://github.com/promptfoo/promptfoo/pull/13504">Promptfooへの取り込み</a>、公開ツールの利用報告、有償納品は確認できていません。',
  '道具を試した感想や、再現できなかった点は<a href="https://github.com/TroroOrosi/TroroOrosi.github.io/issues/new">GitHub</a>で知らせてください。誰でも読める場所なので、個人情報や非公開の資料は載せないでください。',
  '仕事で使う手順の見本も公開しています。<a href="csv-check/">売上CSVの点検</a>、<a href="kintai-rpa/">勤怠カードの入力</a>、<a href="nagashikomi/">75頁の流し込み</a>、<a href="epub-sample/">縦書きEPUBと校正の見本</a>。'],
 foot="FORMEIA（個人の活動です）", footl="ほかの場所", footn=[("GitHub", G+"TroroOrosi"), ("Zenn", "https://zenn.dev/formeia"), ("note", "https://note.com/formeiaproject"), ("X", "https://x.com/FORMEIA")],
 js={'sqlDiff': '答えが違います。', 'sqlSame': 'この組では、たまたま同じです。', 'sqlAll': '0から15までの全{n}通りでは、{bad}通りで違います。', 'copied': '写しました', 'picked': '選びました。写してください', 'liveWait': '調べています', 'liveOpen': '未解決', 'liveClosed': '閉じた', 'liveMerged': '取り込み済み', 'liveRow': 'いま：{st}、コメント{c}件', 'liveDone': '{t}に{n}件を調べました', 'liveFail': 'つながりませんでした。もう一度押す'},
)
