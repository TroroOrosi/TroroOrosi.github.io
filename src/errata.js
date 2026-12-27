/* この頁の実験。外へは何も送らない。通信するのは「GitHubの今の状態」のボタンを押した時だけ。 */
(function () {
  "use strict";
  var T = window.ERRATA_TEXT;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var fmt = function (s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  /* 図は、置かれた幅に合わせて描き直す（狭い画面でも字の大きさを変えない） */
  var width = function (r) { return Math.max(280, Math.min(620, r.clientWidth || 620)); };
  var redraw = [];
  var again = function () { redraw.forEach(function (f) { f(); }); };
  $$("details").forEach(function (d) { d.addEventListener("toggle", again); });
  addEventListener("resize", again);
  var num = function (n) { return Number(n).toLocaleString("en-US"); };

  /* 1 SQL：AND と OR のかっこ */
  (function () {
    var r = $("#x-sql"); if (!r) return;
    var bad = 0, a, b, c;
    for (a = 0; a < 16; a++) for (b = 0; b < 16; b++) for (c = 0; c < 16; c++) if ((a & (b | c)) !== ((a & b) | c)) bad++;
    function draw() {
      var v = {};
      $$("input", r).forEach(function (i) { v[i.name] = +i.value; i.parentNode.querySelector("output").textContent = i.value; });
      var good = v.a & (v.b | v.c), out = (v.a & v.b) | v.c;
      $("[data-e=g]", r).textContent = v.a + " & (" + v.b + " | " + v.c + ")";
      $("[data-e=o]", r).textContent = v.a + " & " + v.b + " | " + v.c;
      $("[data-v=g]", r).textContent = good;
      $("[data-v=o]", r).textContent = out;
      $("[data-v=o]", r).classList.toggle("ng", good !== out);
      $(".res", r).textContent = (good !== out ? T.sqlDiff : T.sqlSame) + fmt(T.sqlAll, { n: num(4096), bad: num(bad) });
    }
    r.addEventListener("input", draw); draw();
  })();


  /* 写す */
  $$("button[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var s = $(b.dataset.copy).textContent, was = b.textContent;
      var done = function (t) { b.textContent = t; setTimeout(function () { b.textContent = was; }, 1800); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(s).then(function () { done(T.copied); }, pick); else pick();
      function pick() { var g = document.createRange(); g.selectNodeContents($(b.dataset.copy)); var q = getSelection(); q.removeAllRanges(); q.addRange(g); done(T.picked); }
    });
  });

  /* GitHub の今の状態（押した時だけ api.github.com を読む） */
  var L = $("#live");
  if (L) L.addEventListener("click", function () {
    L.disabled = true; L.textContent = T.liveWait;
    var rows = $$("[data-gh]"), ok = 0;
    Promise.all(rows.map(function (e) {
      return fetch("https://api.github.com/repos/" + e.dataset.gh, { headers: { Accept: "application/vnd.github+json" } })
        .then(function (q) { if (!q.ok) throw 0; return q.json(); })
        .then(function (j) {
          ok++;
          var st = j.pull_request && j.pull_request.merged_at ? T.liveMerged : j.state === "closed" ? T.liveClosed : T.liveOpen;
          var s = $(".live", e) || $(".st", e).appendChild(document.createElement("span")); s.className = "live";
          s.textContent = fmt(T.liveRow, { st: st, c: j.comments });
        }).catch(function () { });
    })).then(function () {
      L.disabled = false;
      L.textContent = ok ? fmt(T.liveDone, { n: ok, t: new Date().toLocaleTimeString(document.documentElement.lang, { hour: "2-digit", minute: "2-digit" }) }) : T.liveFail;
    });
  });

  /* #sql などで来た人には、その行を開いて見せる */
  function openHash() { var e = location.hash && document.getElementById(location.hash.slice(1)); if (e && e.tagName === "DETAILS") { e.open = true; e.scrollIntoView(); } }
  addEventListener("hashchange", openHash); openHash();
})();
