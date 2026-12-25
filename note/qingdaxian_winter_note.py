#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""冬日紙箋 v3: standalone stationery and public gift links.

Python 3.10+, standard library only. No account or private sender defaults.
The public link holds letter text in its fragment; no letter database is used.
"""
from __future__ import annotations
import argparse
import base64
import json
import re
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit

DEFAULT_BASE_URL = "https://zhanglulu425-tech.github.io/yuisland-gifts/note/"
LIMITS = {"title":36,"to":48,"relation":70,"from":48,"message":900,"together":160,"date":40}
THEMES = {"rose", "pine", "amber"}

TEMPLATE = r'''
<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#eee7e1">
<meta name="description" content="可填寫的冬日電子信紙。寫好後送出連結，收信的人點開就能看。">
<title>晴大仙 · 冬日紙箋</title>
<style>
:root {
  color-scheme: light;
  --paper:#fff9f3; --ink:#493d3a; --muted:#82706e;
  --accent:#a26777; --accent-deep:#744456; --accent-lite:#d8aab4;
  --flower:#c68494; --flower-lite:#efcbd1;
  --leaf:#83958a; --leaf-light:#bac8b9;
  --gold:#b39372; --border:rgba(111,80,76,.16);
  --shadow:rgba(68,43,43,.17); --bg0:#f4eeeb; --bg1:#dfd0ce;
}
* { box-sizing:border-box; }
[hidden] { display:none!important; }
html { min-height:100%; }
body {
  min-height:100%; margin:0; color:var(--ink);
  background:
    radial-gradient(ellipse at 16% 2%,rgba(255,255,255,.86),transparent 49%),
    radial-gradient(ellipse at 84% 90%,rgba(156,107,119,.13),transparent 44%),
    linear-gradient(155deg,var(--bg0),var(--bg1));
  font-family:ui-serif,"Songti TC","Songti SC","Noto Serif CJK TC","Noto Serif CJK SC",Georgia,serif;
  -webkit-font-smoothing:antialiased;
}
body[data-theme="pine"] {
  --paper:#fbfaf4; --ink:#364a45; --muted:#75837e;
  --accent:#627e78; --accent-deep:#385d55; --accent-lite:#9bb7a9;
  --flower:#a4ad9f; --flower-lite:#d6dfd3;
  --leaf:#698474; --leaf-light:#b7c6b9;
  --gold:#a59570; --border:rgba(59,86,76,.15);
  --shadow:rgba(39,67,56,.16); --bg0:#edf1ec; --bg1:#cedbd3;
}
body[data-theme="amber"] {
  --paper:#fffbf2; --ink:#584337; --muted:#8b7968;
  --accent:#ad8066; --accent-deep:#79553f; --accent-lite:#e0bea6;
  --flower:#d7a584; --flower-lite:#f4ddc5;
  --leaf:#9b9775; --leaf-light:#d0cbb3;
  --gold:#c09c68; --border:rgba(126,88,56,.16);
  --shadow:rgba(83,54,32,.16); --bg0:#f8f1e4; --bg1:#e8d6bd;
}
button,input,textarea { font:inherit; }
button { -webkit-tap-highlight-color:transparent; }
button:focus-visible,input:focus-visible,textarea:focus-visible { outline:2px solid var(--accent);outline-offset:3px; }
.page { max-width:1130px; margin:auto; padding:clamp(18px,3vw,36px) 20px 56px; }
.topbar { display:flex; align-items:center; justify-content:space-between; gap:16px; margin-bottom:26px; }
.logo { display:flex; align-items:center; gap:12px; }
.logo-mark { width:38px;height:38px;border:1px solid var(--border);border-radius:12px;display:grid;place-items:center;color:var(--accent-deep);background:rgba(255,255,255,.45);box-shadow:inset 0 0 0 4px rgba(255,255,255,.2); }
.logo-name { font-size:13px;letter-spacing:.2em;color:var(--accent-deep);font-weight:600; }
.logo-sub { margin-top:4px;font:10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.23em;color:var(--muted); }
.top-actions { display:flex;align-items:center;gap:8px;flex-wrap:wrap;justify-content:flex-end; }
.btn {
  border:1px solid var(--border);padding:11px 15px;border-radius:99px;background:rgba(255,255,255,.63);
  color:var(--accent-deep);font:500 13px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;
  cursor:pointer;transition:transform .17s ease,background .17s ease,box-shadow .17s ease;
}
.btn:hover { transform:translateY(-1px);background:rgba(255,255,255,.88);box-shadow:0 8px 20px rgba(65,50,48,.08); }
.btn.primary { background:var(--accent-deep);color:#fff;border-color:transparent; }
.btn.primary:hover { background:var(--accent); }
.btn.quiet { border-color:transparent;background:transparent; }
.btn:active { transform:translateY(1px); }
.hero { display:flex;flex-direction:column;align-items:center;text-align:center;gap:9px;padding:6px 0 16px; }
.hero .overline { font:600 10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;color:var(--accent);letter-spacing:.3em; }
.hero h1 { margin:0;font-size:clamp(22px,3vw,30px);font-weight:500;letter-spacing:.12em;color:var(--accent-deep); }
.hero p { margin:0;color:var(--muted);font-size:13px;line-height:1.7;letter-spacing:.05em; }
.stage { display:flex;justify-content:center;align-items:flex-start;margin-top:22px;position:relative; }
.letter-wrap { position:relative;width:min(680px,100%);padding:0 12px 22px; }
.envelope { position:absolute;left:3%;right:3%;top:22px;bottom:12px;background:#ead8d4;transform:rotate(-2deg);border-radius:12px;box-shadow:0 25px 48px var(--shadow); }
.envelope:after { content:"";position:absolute;inset:0;border:1px solid rgba(121,84,81,.12);border-radius:12px; }
.letter {
  position:relative;isolation:isolate;min-height:780px;padding:clamp(34px,6vw,57px) clamp(30px,7vw,66px) 34px;
  background:
    radial-gradient(circle at 13% 89%,rgba(210,162,167,.08),transparent 27%),
    repeating-linear-gradient(0deg,transparent 0 37px,rgba(115,92,86,.018) 38px 39px),
    var(--paper);
  border:1px solid rgba(117,92,83,.13);
  border-radius:5px 7px 5px 5px;
  box-shadow:0 18px 47px var(--shadow),0 1px 3px rgba(88,61,60,.06),inset 0 0 0 12px rgba(255,255,255,.24);
  overflow:hidden;
}
.letter:before { content:"";position:absolute;inset:16px;border:1px solid rgba(154,113,107,.11);pointer-events:none;z-index:0; }
.letter:after { content:"";position:absolute;width:190px;height:190px;right:-50px;bottom:-92px;background:radial-gradient(circle,rgba(210,154,163,.1),transparent 72%);pointer-events:none; }
.flower-engraving { position:absolute;right:-27px;top:-19px;width:clamp(175px,32vw,266px);opacity:.88;z-index:0;pointer-events:none;filter:drop-shadow(0 3px 4px rgba(108,70,66,.05)); }
.corner-botanic { position:absolute;left:-24px;bottom:-30px;width:185px;opacity:.52;transform:rotate(-7deg);pointer-events:none; }
.letter-head { position:relative;z-index:1;margin-bottom:65px;max-width:75%; }
.edition { display:flex;align-items:center;gap:8px;color:var(--accent);font:600 10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.26em; }
.edition:before { content:"";display:inline-block;width:21px;height:1px;background:var(--gold); }
.letter-title { margin:26px 0 10px;font-size:clamp(29px,6.4vw,43px);font-weight:500;letter-spacing:.12em;line-height:1.4;color:var(--accent-deep);overflow-wrap:anywhere; }
.letter-caption { font:11px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.11em;color:var(--muted); }
.letter-divider { margin-top:24px;width:90px;height:1px;background:linear-gradient(to right,var(--gold),transparent); }
.to-line { position:relative;z-index:1;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px; }
.small-label { font:600 10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.17em;color:var(--muted);text-transform:uppercase; }
.to-value { font-size:23px;font-weight:500;letter-spacing:.05em;overflow-wrap:anywhere; }
.relation { position:relative;z-index:1;margin-bottom:38px;display:inline-block;padding-bottom:7px;border-bottom:1px solid var(--border); }
.relation .relation-value { margin-left:9px;color:var(--accent);font-size:13px;letter-spacing:.06em;overflow-wrap:anywhere; }
.message { position:relative;z-index:1;min-height:183px;font-size:clamp(18px,3vw,22px);line-height:2.05;letter-spacing:.06em;white-space:pre-wrap;overflow-wrap:anywhere; }
.invite { position:relative;z-index:1;margin:14px 0 32px;padding:20px 22px;border:1px solid rgba(157,115,115,.18);border-radius:3px;background:linear-gradient(135deg,rgba(218,170,179,.12),rgba(255,255,255,.25)); }
.invite .invite-label { font:600 10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.22em;color:var(--accent);margin-bottom:11px; }
.invite-text { font-size:15px;line-height:1.9;white-space:pre-wrap;overflow-wrap:anywhere; }
.letter-foot { position:relative;z-index:1;display:flex;justify-content:space-between;align-items:flex-end;gap:18px;margin-top:55px;padding-top:15px; }
.signature { min-width:0; }
.from-prefix { color:var(--muted);font:600 10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.2em;margin-bottom:9px; }
.signature-name { color:var(--accent-deep);font-size:23px;letter-spacing:.05em;overflow-wrap:anywhere; }
.letter-date { margin-top:10px;color:var(--muted);font-size:12px; }
.wax { position:relative;flex:none;width:94px;height:94px;display:grid;place-items:center;transform:rotate(-12deg); }
.wax:before { content:"";position:absolute;inset:1px;border-radius:46% 53% 49% 54% / 48% 44% 55% 50%;background:radial-gradient(circle at 27% 19%,#ce939f,var(--accent) 45%,var(--accent-deep) 95%);box-shadow:inset 0 0 0 3px rgba(255,238,233,.22),inset -8px -11px 12px rgba(66,36,44,.15),3px 9px 12px rgba(87,45,52,.2); }
.wax:after { content:"";position:absolute;inset:9px;border:1px solid rgba(255,240,227,.55);border-radius:50%; }
.fox { position:relative;z-index:1;width:49px;height:49px;opacity:.92;transform:rotate(12deg); }
.footnote { position:relative;z-index:1;text-align:center;margin-top:43px;color:var(--muted);font:10px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.17em; }
.footnote span { margin:0 8px;color:var(--gold); }
.after-note { margin-top:26px;text-align:center;color:var(--muted);font:12px/1.8 ui-sans-serif,-apple-system,"PingFang TC",sans-serif; }
.editor {
  display:none;position:relative;width:min(670px,100%);margin:20px auto 0;padding:clamp(20px,4vw,28px);
  border:1px solid var(--border);border-radius:21px;background:rgba(255,252,250,.78);
  box-shadow:0 18px 48px rgba(69,44,45,.09);backdrop-filter:blur(8px);
  font-family:ui-sans-serif,-apple-system,BlinkMacSystemFont,"PingFang TC",sans-serif;
}
.editor.open { display:block;animation:appear .2s ease-out both; }
.editor-heading { display:flex;justify-content:space-between;align-items:center;margin-bottom:6px; }
.editor-heading h2 { margin:0;font:600 17px ui-sans-serif,-apple-system,"PingFang TC",sans-serif;letter-spacing:.07em;color:var(--accent-deep); }
.editor-desc { margin:0 0 20px;font-size:12px;line-height:1.9;color:var(--muted); }
.fields { display:grid;grid-template-columns:1fr 1fr;gap:13px 17px; }
.field-group { margin-bottom:15px; }
.field-group label { display:block;margin-bottom:7px;color:#665955;font-size:12px;line-height:1.4; }
.field-group .optional {color:var(--muted);font-size:11px;}
.field-group input,.field-group textarea { width:100%;border-radius:11px;border:1px solid rgba(128,95,87,.18);background:rgba(255,255,255,.84);color:var(--ink);font-size:16px;line-height:1.5;padding:12px 13px;outline:none;transition:border-color .2s ease,box-shadow .2s ease; }
.field-group input:focus,.field-group textarea:focus { border-color:var(--accent-lite);box-shadow:0 0 0 3px rgba(181,126,141,.11); }
.field-group textarea { min-height:125px;resize:vertical; }
.theme-picker { display:flex;gap:9px;flex-wrap:wrap;margin:8px 0 20px; }
.swatch { display:flex;align-items:center;gap:8px;padding:8px 12px;border-radius:99px;background:#fff;border:1px solid var(--border);color:#6f5c58;font-size:12px;cursor:pointer; }
.swatch:before { content:"";width:14px;height:14px;border-radius:50%;background:var(--swatch);box-shadow:inset 0 0 0 3px rgba(255,255,255,.35); }
.swatch[aria-pressed="true"] { border-color:var(--accent);color:var(--accent-deep);box-shadow:0 0 0 2px rgba(173,112,129,.1); }
.editor-bottom { display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:7px; }
.explain { font:11px/1.8 ui-sans-serif,-apple-system,"PingFang TC",sans-serif;color:var(--muted);margin:18px 0 0; }
.status { position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translate(-50%,12px);opacity:0;pointer-events:none;z-index:20;background:#403634;color:white;border-radius:99px;padding:11px 17px;max-width:calc(100% - 20px);text-align:center;font:13px/1.4 ui-sans-serif,-apple-system,"PingFang TC",sans-serif;box-shadow:0 8px 25px rgba(40,30,30,.2);transition:.2s ease; }
.status.show { opacity:1;transform:translate(-50%,0); }
@keyframes appear { from { opacity:0;transform:translateY(-8px) } to { opacity:1;transform:none } }
@media(max-width:720px) {
  .page { padding:18px 12px 40px; }
  .topbar { align-items:flex-start;margin-bottom:21px; }
  .logo { gap:8px; }
  .logo-mark { width:33px;height:33px; }
  .logo-name { font-size:12px;letter-spacing:.09em; }
  .logo-sub { letter-spacing:.11em; }
  .top-actions .btn { padding:9px 10px;font-size:12px; }
  .hero { padding-top:0; }
  .letter-wrap { padding:0 5px 16px; }
  .envelope { left:0;right:0;top:18px; }
  .letter { min-height:675px;padding:35px 27px 28px; }
  .letter:before { inset:11px; }
  .letter-head { max-width:78%;margin-bottom:56px; }
  .letter-title { margin-top:23px; }
  .flower-engraving { right:-45px;top:-25px;width:190px; }
  .message { min-height:155px; }
  .invite { padding:14px 15px; }
  .wax { width:74px;height:74px; }
  .fox { width:42px;height:42px; }
  .footnote { margin-top:34px; }
  .fields { grid-template-columns:1fr;gap:0; }
}
@media(max-width:440px) {
  .topbar { flex-direction:column;align-items:stretch;gap:12px; }
  .top-actions { justify-content:space-between;gap:6px; }
  .top-actions .btn { flex:1;white-space:nowrap;font-size:11px; }
  .hero h1 { font-size:22px; }
  .letter { padding:32px 23px 27px; }
  .letter-head { max-width:85%; }
  .letter-title { font-size:29px; }
  .edition { font-size:9px; }
  .flower-engraving { width:168px;right:-49px;top:-10px;opacity:.72; }
  .to-value { font-size:21px; }
  .message { font-size:18px; }
  .letter-foot { margin-top:34px; }
}
@media(prefers-reduced-motion:reduce) { *,*:before,*:after { animation:none!important;transition:none!important;scroll-behavior:auto!important; } }
@media print {
  @page { size:A5; margin:0; }
  body { background:#fff!important;-webkit-print-color-adjust:exact;print-color-adjust:exact; }
  .page { margin:0; padding:0;max-width:none; }
  .topbar,.hero,.editor,.after-note,.status { display:none!important; }
  .stage { margin:0; }
  .letter-wrap { width:100%;padding:0; }
  .envelope { display:none; }
  .letter { box-shadow:none;border:0;min-height:210mm;width:100%;padding:18mm 17mm; }
}

/* Separate writing from the quiet recipient view. */
html,body { max-width:100%; }
.page,.stage,.letter-wrap,.letter,.topbar,.top-actions,.editor,.share-panel { min-width:0; }
.envelope { transform:rotate(-1.1deg);left:4%;right:4%; }
.hero h1 { letter-spacing:.06em; }
.product-step { margin-top:8px!important;font-size:11px!important; }
.top-actions { max-width:100%; }
.top-actions .btn { min-height:42px; }
.signature-name,.relation-value,.invite-label,.edition { overflow-wrap:anywhere; }
.wax { width:82px;height:82px;transform:rotate(-9deg); }
.wax:before { inset:0;border-radius:48% 52% 47% 53% / 51% 46% 54% 49%;background:radial-gradient(ellipse at 29% 24%,var(--accent-lite),var(--accent) 56%,var(--accent-deep) 100%);box-shadow:inset 1px 2px 3px rgba(255,255,255,.3),inset -3px -4px 7px rgba(52,29,31,.15),2px 5px 8px rgba(55,35,36,.12); }
.wax:after { display:none; }
.seal { position:relative;z-index:1;width:72px;height:72px;color:rgba(255,243,227,.75);filter:drop-shadow(0 1px 0 rgba(72,42,43,.2)); }
.share-panel,.notice { max-width:670px;margin:24px auto;padding:24px;border:1px solid var(--border);border-radius:16px;background:rgba(255,252,250,.88);font:13px/1.8 ui-sans-serif,-apple-system,"PingFang TC",sans-serif;overflow-wrap:anywhere; }
.share-heading { font:500 22px ui-serif,"Songti TC",serif;color:var(--accent-deep); }
.share-panel p { margin:8px 0 14px;color:var(--muted); }
.share-panel label { display:block;font-size:11px;margin-bottom:6px;color:var(--muted); }
#giftLink { width:100%;min-width:0;padding:12px;border:1px solid var(--border);border-radius:8px;background:#fff;color:var(--ink);font:14px/1.5 ui-sans-serif,sans-serif; }
.share-actions { display:flex;gap:9px;flex-wrap:wrap;margin-top:14px; }
#copyStatus { margin-bottom:0;font-size:12px; }
.field-error,.notice { color:#804d4a; }
.agent-guide { max-width:650px;margin:34px auto 0;font:12px/1.9 ui-sans-serif,-apple-system,"PingFang TC",sans-serif;color:var(--muted);overflow-wrap:anywhere; }
.agent-guide summary { cursor:pointer;color:var(--accent-deep); }
.agent-guide a { color:var(--accent-deep);text-underline-offset:3px; }
.agent-guide code { font-size:11px; }
body[data-view="preview"] #newButton,body[data-view="preview"] #downloadButton,
body[data-view="write"] #newButton,body[data-view="write"] #downloadButton,
body[data-view="ready"] #newButton { display:none; }
body[data-view="read"] .logo,body[data-view="read"] .hero,body[data-view="read"] .editor,
body[data-view="read"] #editButton,body[data-view="read"] .after-note,
body[data-view="read"] .agent-guide { display:none!important; }
body[data-view="read"] .topbar { justify-content:flex-end;max-width:680px;margin:0 auto 12px; }
body[data-view="read"] .stage { margin-top:0; }
body[data-view="read"] .page { padding-top:18px; }
body[data-view="ready"] .hero,body[data-view="ready"] .after-note { display:none; }
body[data-view="error"] .stage,body[data-view="error"] .after-note,
body[data-view="error"] #downloadButton,body[data-view="error"] #newButton { display:none; }
@media(max-width:440px) {
  .top-actions { justify-content:flex-start; }
  .top-actions .btn { flex:0 1 auto;white-space:normal;font-size:12px;padding:11px 14px; }
  body[data-view="read"] .topbar { align-items:flex-end; }
  .letter-head { max-width:84%; }
  .letter-title { font-size:28px;letter-spacing:.05em; }
  .edition { display:block;font-size:8px;letter-spacing:.15em; }
  .edition:before { margin-right:8px;vertical-align:middle; }
  .letter-foot { gap:12px; }
  .wax { width:68px;height:68px; }
  .seal { width:60px;height:60px; }
  .hero h1 { font-size:23px;line-height:1.65; }
  .share-panel { padding:20px; }
  .share-actions .btn { min-height:44px; }
  .editor-heading h2 { font-size:16px; }
}
@media print { .share-panel,.agent-guide,.notice,noscript { display:none!important; } }

</style>
</head>
<body data-theme="rose" data-view="preview">
<div class="page">
  <header class="topbar">
    <div class="logo" aria-label="晴大仙冬日紙箋">
      <div class="logo-mark" aria-hidden="true">❧</div>
      <div><div class="logo-name">晴大仙 · 留箋舖</div><div class="logo-sub">LITTLE LETTER ATELIER</div></div>
    </div>
    <nav class="top-actions" aria-label="紙箋操作">
      <button type="button" class="btn primary" id="editButton">開始寫這封信</button>
      <button type="button" class="btn" id="newButton">另寫一封</button>
      <button type="button" class="btn" id="downloadButton">保存這封信</button>
    </nav>
  </header>

  <section class="hero">
    <div class="overline">WINTER POST • 暖冬來信</div>
    <h1>把想說的話，裝進一張冬日信紙。</h1>
    <p>可填寫的電子信紙 · 三款紙色 · 完成後直接送連結<br>收信的人點開就能看，免登入、免安裝。</p>
    <p class="product-step">寫下心意 → 取得成品連結 → 帶回家送給對方</p>
  </section>

  <section class="notice" id="linkError" role="alert" hidden></section>
  <section class="share-panel" id="sharePanel" aria-label="帶走這封信" hidden>
    <div class="share-heading">信已經寫好了。</div>
    <p>把下面這個連結送給對方，打開就是你寫好的信。</p>
    <label for="giftLink">這封信的成品連結</label>
    <input id="giftLink" type="text" readonly spellcheck="false" autocapitalize="off" aria-describedby="copyStatus">
    <div class="share-actions"><button type="button" class="btn primary" id="shareButton">複製連結，帶回家</button><button type="button" class="btn" id="nativeShareButton" hidden>分享給對方</button><button type="button" class="btn quiet" id="previewButton">預覽收信畫面</button></div>
    <p id="copyStatus" role="status" aria-live="polite">也可以長按上面的網址，選擇複製。</p>
  </section>
  <section class="editor" id="editor" aria-label="編輯紙箋">
    <div class="editor-heading"><h2>替這張紙填上你的話</h2><button type="button" class="btn quiet" id="closeEditor">收起</button></div>
    <p class="editor-desc">寫下想說的話就好。稱呼、落款和關係都能留白。</p>
    <div class="field-group"><label>紙色</label><div class="theme-picker" role="group" aria-label="選擇紙色"><button type="button" class="swatch" data-pick-theme="rose" style="--swatch:#c58b98" aria-pressed="true">煙粉玫瑰</button><button type="button" class="swatch" data-pick-theme="pine" style="--swatch:#75988b" aria-pressed="false">冬松霧綠</button><button type="button" class="swatch" data-pick-theme="amber" style="--swatch:#dcba92" aria-pressed="false">暖燈奶杏</button></div></div>
    <div class="fields">
      <div class="field-group"><label for="editTitle">紙箋標題</label><input id="editTitle" placeholder="寄一小片冬天"></div>
      <div class="field-group"><label for="editTo">給誰 <span class="optional">任何稱呼都可以</span></label><input id="editTo" placeholder="給重要的你"></div>
      <div class="field-group"><label for="editRelation">彼此怎麼稱呼 <span class="optional">可留白</span></label><input id="editRelation" placeholder="你們自己喜歡的詞"></div>
      <div class="field-group"><label for="editFrom">落款</label><input id="editFrom" placeholder="你的名字或稱呼"></div>
    </div>
    <div class="field-group"><label for="editMessage">最想留下的話 <span class="optional">最多 900 字</span></label><textarea id="editMessage" placeholder="寫些真的想說的話。"></textarea></div>
    <div class="field-group"><label for="editTogether">想一起做件小事 <span class="optional">可留白</span></label><input id="editTogether" placeholder="例如：今晚一起看一章書"></div>
    <p class="field-error" id="formError" role="alert" hidden></p>
    <div class="editor-bottom"><button type="button" class="btn primary" id="finishButton">寫好了，取得送信連結</button><button type="button" class="btn quiet" id="resetButton">清空，從頭寫</button></div>
    <p class="explain">信的內容隨連結帶走；拿到完整連結的人就能閱讀。你也可以保存成單一 HTML 檔。</p>
  </section>
  <main class="stage">
    <div class="letter-wrap">
      <div class="envelope" aria-hidden="true"></div>
      <article class="letter" id="letter" aria-label="可以送出的冬日紙箋">
        <svg class="flower-engraving" viewBox="0 0 270 285" aria-hidden="true">
          <g fill="none" stroke="var(--leaf)" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" opacity=".85">
            <path d="M245-5C225 40 203 56 173 85c-22 21-36 39-59 72-21 29-40 53-88 80"/>
            <path d="M208 49c14-6 29-8 43-4M191 67c-1-22 6-32 17-42M162 98c-25-7-34-19-43-32M136 129c17 0 32-7 43-21M101 171c-24-3-38-13-48-27M72 205c13-11 30-13 45-12"/>
            <path d="M208 51c8-14 24-17 37-9-6 14-20 21-37 9ZM187 71c-5-15-1-27 15-39 8 16 1 30-15 39ZM163 98c-15 4-29-4-36-17 17-5 30 1 36 17ZM140 129c6-13 19-19 34-18-4 17-18 24-34 18ZM102 170c-14 6-27 2-38-12 14-8 28-4 38 12ZM78 199c6-16 17-24 33-22-4 16-15 26-33 22Z" fill="var(--leaf-light)" fill-opacity=".48"/>
          </g>
          <g transform="translate(210 55) rotate(14)">
            <path d="M-19-15C-42-17-49 12-30 25c15 19 39 15 54-2C43 6 25-27 1-25c-15-14-29-7-20 10Z" fill="var(--flower-lite)"/>
            <path d="M-24-8C-41 6-21 25-4 29 15 31 35 11 22-8 9-27-16-23-24-8Z" fill="var(--flower)" opacity=".73"/>
            <path d="M-17-6c-10 14 0 27 14 27C10 24 23 9 12-3 4-13-10-15-17-6Z" fill="var(--flower-lite)"/>
            <path d="M-8 6c-5 7 1 14 9 12 8-2 12-9 6-13-5-4-12-2-15 1Z" fill="var(--flower)"/>
            <path d="M-12 9c9-12 18-5 12 2" fill="none" stroke="var(--accent-deep)" stroke-width="1.2" opacity=".45"/>
          </g>
          <g transform="translate(143 109) rotate(-18) scale(.75)">
            <path d="M-19-15C-42-17-49 12-30 25c15 19 39 15 54-2C43 6 25-27 1-25c-15-14-29-7-20 10Z" fill="var(--flower-lite)"/>
            <path d="M-24-8C-41 6-21 25-4 29 15 31 35 11 22-8 9-27-16-23-24-8Z" fill="var(--flower)" opacity=".72"/>
            <path d="M-17-6c-10 14 0 27 14 27C10 24 23 9 12-3 4-13-10-15-17-6Z" fill="var(--flower-lite)"/>
            <path d="M-8 6c-5 7 1 14 9 12 8-2 12-9 6-13-5-4-12-2-15 1Z" fill="var(--flower)"/>
          </g>
          <g fill="var(--flower-lite)" stroke="var(--accent-lite)" stroke-width="1" opacity=".93">
            <path d="M222 123c-4-13 7-20 14-11 9-13 21-2 13 10 14 4 8 17-4 17-2 15-17 13-20 2-15 6-22-10-3-18Z"/>
            <path d="M184 145c-3-10 5-16 11-9 8-10 16-2 10 7 12 4 6 13-3 14-3 11-14 11-15 2-12 4-16-9-3-14Z"/>
            <path d="M245 170c-3-10 5-15 11-9 7-9 17-1 10 8 10 5 5 15-4 14-3 11-14 10-15 1-12 3-17-10-2-14Z"/>
          </g>
          <g fill="var(--gold)" opacity=".76"><circle cx="236" cy="128" r="2.6"/><circle cx="194" cy="150" r="2.5"/><circle cx="254" cy="175" r="2.5"/></g>
          <g stroke="var(--gold)" stroke-width="1" opacity=".58"><path d="M81 75v8M77 79h8M53 128v7M49.5 131.5h7M207 201v8M203 205h8"/></g>
        </svg>
        <svg class="corner-botanic" viewBox="0 0 190 190" aria-hidden="true"><g fill="none" stroke="var(--leaf)" stroke-width="1.5"><path d="M-9 174C21 162 39 144 54 115s38-48 76-61"/><path d="M52 118c-19-7-29-16-32-33M65 94c16-2 25-10 29-23M91 72c-11-12-15-25-13-41"/></g><g fill="var(--leaf-light)" opacity=".7"><path d="M49 121c-23-2-33-15-31-35 20 6 31 18 31 35ZM65 96c5-20 16-27 33-27-4 18-14 28-33 27ZM91 74c-18-9-21-26-12-42 13 11 17 25 12 42Z"/></g></svg>

        <div class="letter-head">
          <div class="edition">NO. 01 · WINTER EDITION</div>
          <h2 class="letter-title" id="viewTitle">寄一小片冬天</h2>
          <div class="letter-caption">小小一張，留給想珍惜的時刻。</div>
          <div class="letter-divider" aria-hidden="true"></div>
        </div>

        <div class="to-line" id="toBlock"><span class="small-label">TO</span><span class="to-value" id="viewTo">重要的你</span></div>
        <div class="relation" id="relationBlock"><span class="small-label">OUR WORD</span><span class="relation-value" id="viewRelation"></span></div>
        <div class="message" id="viewMessage">今天想把一句話留給你。</div>

        <aside class="invite" id="inviteBlock"><div class="invite-label">A LITTLE THING TOGETHER · 一起做件小事</div><div class="invite-text" id="viewTogether"></div></aside>

        <div class="letter-foot">
          <div class="signature"><div class="from-prefix" id="fromPrefix">WITH WARMTH, FROM</div><div class="signature-name" id="viewFrom">留箋者</div><div class="letter-date" id="viewDate"></div></div>
          <div class="wax" aria-label="月桂壓紋封印">
            <svg class="seal" viewBox="0 0 80 80" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="40" cy="40" r="30" opacity=".55"/><circle cx="40" cy="40" r="27" opacity=".25"/><path d="M40 61C23 51 20 39 29 24M40 61c17-10 20-22 11-37"/><path d="M29 25c-7 0-10 5-8 11 5-1 8-5 8-11Zm-6 12c-6 3-6 9-1 13 4-4 4-8 1-13Zm4 13c-3 5 0 10 6 10 1-5-1-8-6-10Zm24-25c7 0 10 5 8 11-5-1-8-5-8-11Zm6 12c6 3 6 9 1 13-4-4-4-8-1-13Zm-4 13c3 5 0 10-6 10-1-5 1-8 6-10Z"/><path d="m40 27 2.3 9.4L51 39l-8.7 2.6L40 51l-2.3-9.4L29 39l8.7-2.6Z"/><path d="M37 62h6"/></g></svg>
          </div>
        </div>
        <div class="footnote">A LITTLE LETTER <span>✧</span> WITH CARE</div>
      </article>
    </div>
  </main>
  <p class="after-note">上方是信紙預覽。給誰、怎麼稱呼、留下什麼話，都由你決定。</p>


  <details class="agent-guide"><summary>不操作網頁，也能直接寫好帶走</summary><p>在公開網址後接 <code>#to=稱呼&amp;from=落款&amp;message=內容&amp;theme=rose</code>。每個值使用網址編碼，收信人打開就會看到成品。<a href="./guide.txt">查看完整填寫格式與範例</a>。</p><p>文字放在 # 後面，不會隨一般網頁請求送到網站；連結本身能讀出內容，請只交給想分享的人。</p></details>
  <noscript><p class="notice">這張電子信紙需要瀏覽器開啟 JavaScript 才能讀取連結中的內容。若收到的是已保存的信件，正文仍顯示在上方。</p></noscript>
</div>
<div class="status" id="status" role="status" aria-live="polite"></div>
<script id="initialData" type="application/json">__INITIAL_JSON__</script>
<script id="appConfig" type="application/json">__APP_CONFIG__</script>
<script>
(function () {
'use strict';
const $ = id => document.getElementById(id);
const config = JSON.parse($('appConfig').textContent || '{}');
const limits = {title:36,to:48,relation:70,from:48,message:900,together:160,date:40};
const labels = {title:'標題',to:'收信稱呼',relation:'彼此的稱呼',from:'落款',message:'正文',together:'一起做的小事',date:'日期'};
const fields = {title:'editTitle',to:'editTo',relation:'editRelation',from:'editFrom',message:'editMessage',together:'editTogether'};
const themes = new Set(['rose','pine','amber']);
let state, chosenTheme='rose', view='preview', authorView=false, timer, lastShownLink='';
const returnButton=document.createElement('button');
returnButton.id='returnButton';returnButton.type='button';returnButton.className='btn primary';returnButton.textContent='回到送信連結';returnButton.hidden=true;
document.querySelector('.top-actions').prepend(returnButton);

function fail(message,key) { const e=new Error(message);e.key=key;e.userMessage=true;throw e; }
function clean(p) {
  if (!p || typeof p!=='object' || Array.isArray(p)) fail('信件格式不完整，請取得原來的完整連結。');
  const out={};
  for (const [key,max] of Object.entries(limits)) {
    const value=p[key] == null ? '' : p[key];
    if (typeof value!=='string') fail(labels[key]+'需要是文字。',key);
    if (Array.from(value).length>max) fail(labels[key]+'最多 '+max+' 字；內容尚未送出，請縮短後再完成。',key);
    out[key]=value;
  }
  if (p.theme != null && !themes.has(p.theme)) fail('這個紙色無法辨識，請使用 rose、pine 或 amber。');
  out.theme=p.theme || 'rose';
  return out;
}
function encode(p) {
  let raw='';for (const b of new TextEncoder().encode(JSON.stringify(p))) raw+=String.fromCharCode(b);
  return btoa(raw).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
}
function decode(s) {
  if (!/^[A-Za-z0-9_-]+$/.test(s)) fail('連結中的信件資料不完整。');
  const raw=s.replace(/-/g,'+').replace(/_/g,'/');
  const bytes=Uint8Array.from(atob(raw+'='.repeat((4-raw.length%4)%4)),c=>c.charCodeAt(0));
  return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(bytes));
}
function incoming() {
  const raw=location.hash.slice(1);
  if (!raw) return null;
  if (raw.length>22000) fail('這封信的連結過長，請確認收到的是完整成品連結。');
  for (const part of raw.split('&')) decodeURIComponent(part.replace(/\+/g,' '));
  const params=new URLSearchParams(raw), data={};
  if (params.has('p')) {
    if (params.getAll('p').length!==1 || Array.from(params.keys()).length!==1) fail('信件連結格式不完整。');
    return clean(decode(params.get('p')));
  }
  for (const [key,value] of params) {
    if (!Object.prototype.hasOwnProperty.call(limits,key) && key!=='theme') fail('連結含有無法辨識的欄位，請複製完整成品連結。');
    if (Object.prototype.hasOwnProperty.call(data,key)) fail('信件欄位重複，請複製完整成品連結。');
    data[key]=value;
  }
  if (!('message' in data)) fail('連結還沒有信件正文，請讓寄信的人完成後再複製成品連結。');
  return clean(data);
}
function baseURL() {
  const u=new URL(config.base_url);
  if (!['https:','http:'].includes(u.protocol) || u.username || u.password) fail('送信網址尚未設定完成。');
  u.hash='';u.search='';return u.href;
}
function giftURL() { return baseURL()+'#p='+encode(state); }
function text(id,value) { $(id).textContent=value; }
function setView(next) { view=next;render(); }
function render() {
  document.body.dataset.view=view;document.body.dataset.theme=state.theme;chosenTheme=state.theme;
  const preview=view==='preview' || view==='write';
  text('viewTitle',state.title || '寄一小片冬天');
  text('viewTo',state.to || (preview?'收信稱呼，由你填寫':''));$('toBlock').hidden=!state.to && !preview;
  $('relationBlock').hidden=!state.relation.trim();text('viewRelation',state.relation);
  text('viewMessage',state.message || (preview?'把今天想說的話，安安靜靜留在這裡。\n\n紙色、稱呼、落款，都能換成你喜歡的樣子。':''));
  $('inviteBlock').hidden=!state.together.trim();text('viewTogether',state.together);
  text('viewFrom',state.from);$('fromPrefix').hidden=!state.from.trim();$('viewFrom').hidden=!state.from.trim();
  text('viewDate',state.date);$('viewDate').hidden=!state.date.trim();
  $('editor').classList.toggle('open',view==='write');
  $('sharePanel').hidden=view!=='ready';
  $('linkError').hidden=view!=='error';
  $('editButton').textContent=view==='ready'?'再修改一下':'開始寫這封信';
  returnButton.hidden=!(view==='read' && authorView);
  if(view==='ready') {
    const nextLink=giftURL();$('giftLink').value=nextLink;
    if(nextLink!==lastShownLink)text('copyStatus','也可以長按上面的網址，選擇複製。');
    lastShownLink=nextLink;
  }
  for (const button of document.querySelectorAll('[data-pick-theme]')) button.setAttribute('aria-pressed',button.dataset.pickTheme===state.theme?'true':'false');
  document.title=preview?'冬日紙箋 · 晴大仙留箋舖':(state.title || '寄一小片冬天');
}
function syncForm() { for (const [key,id] of Object.entries(fields)) $(id).value=state[key]; }
function collect() { const p={...state,theme:chosenTheme};for(const [key,id] of Object.entries(fields))p[key]=$(id).value;return clean(p); }
function formError(e) { text('formError',e.message);$('formError').hidden=false;if(e.key && fields[e.key])$(fields[e.key]).focus(); }
function clearError() { $('formError').hidden=true;text('formError',''); }
function notify(s) { clearTimeout(timer);text('status',s);$('status').classList.add('show');timer=setTimeout(()=>$('status').classList.remove('show'),3200); }
function rememberURL() { try {history.replaceState(null,'','#p='+encode(state));}catch(_){} }
function edit() { syncForm();clearError();setView('write');$('editor').scrollIntoView({behavior:'smooth',block:'start'}); }
function finish() {
  try {
    state=collect();if(!state.message.trim())fail('先寫下一句想送出的話。','message');
    clearError();authorView=true;rememberURL();setView('ready');
    $('sharePanel').scrollIntoView({behavior:'smooth',block:'start'});
  }catch(e){formError(e);}
}
function startNew() {
  state=clean({});authorView=false;syncForm();clearError();
  try{history.replaceState(null,'',location.pathname+location.search);}catch(_){}
  edit();
}
function load() {
  try {
    const from=incoming();
    const initial=JSON.parse($('initialData').textContent || '{}');
    state=clean(from || initial);
    if(from && !state.message.trim())fail('這個連結尚未包含寫好的正文。請讓寄信的人完成後再分享。');
    authorView=false;setView(state.message.trim()?'read':'preview');syncForm();
  }catch(e){
    state=clean({});authorView=false;syncForm();text('linkError','這個連結沒有讀完整。'+(e.userMessage?e.message:'請重新複製原來的完整連結。'));setView('error');
  }
}
$('editButton').addEventListener('click',edit);
$('closeEditor').addEventListener('click',()=>{
  try{
    const collected=collect();
    if(authorView && !collected.message.trim())fail('先寫下一句想送出的話，再收好這封信。','message');
    state=collected;if(authorView)rememberURL();setView(authorView?'ready':'preview');
  }catch(e){formError(e);}
});
$('newButton').addEventListener('click',startNew);
$('finishButton').addEventListener('click',finish);
$('resetButton').addEventListener('click',()=>{if(!Object.values(fields).some(id=>$(id).value.trim()) || window.confirm('要清空這封尚未送出的信嗎？'))startNew();});
$('previewButton').addEventListener('click',()=>{setView('read');window.scrollTo({top:0,behavior:'smooth'});});
returnButton.addEventListener('click',()=>{setView('ready');$('sharePanel').scrollIntoView({behavior:'smooth',block:'start'});});
for(const button of document.querySelectorAll('[data-pick-theme]'))button.addEventListener('click',()=>{
  chosenTheme=button.dataset.pickTheme;
  try{state=collect();clearError();render();}catch(e){formError(e);}
});
for(const id of Object.values(fields))$(id).addEventListener('input',()=>{
  try{state=collect();clearError();render();}catch(e){text('formError',e.message);$('formError').hidden=false;}
});
$('giftLink').addEventListener('focus',()=>{$('giftLink').select();});
$('shareButton').addEventListener('click',async()=>{
  const input=$('giftLink');input.value=giftURL();
  try {
    if(!navigator.clipboard || !navigator.clipboard.writeText)throw new Error('clipboard unavailable');
    await navigator.clipboard.writeText(input.value);
    text('copyStatus','已複製。把這個連結貼給對方，就能讀到你的信。');notify('成品連結已複製');
  }catch(_){input.focus();input.select();input.setSelectionRange(0,input.value.length);text('copyStatus','請長按或選取上面的網址，手動複製後送給對方。');}
});
if(typeof navigator.share==='function'){
  $('nativeShareButton').hidden=false;
  $('nativeShareButton').addEventListener('click',async()=>{
    try{await navigator.share({title:state.title || '一封寫給你的信',url:giftURL()});}
    catch(e){if(e.name!=='AbortError')text('copyStatus','也可以複製上面的完整連結，再貼給對方。');}
  });
}
$('downloadButton').addEventListener('click',()=>{
  const clone=document.documentElement.cloneNode(true);
  clone.querySelector('#initialData').textContent=JSON.stringify(state).replace(/</g,'\\u003c').replace(/>/g,'\\u003e').replace(/&/g,'\\u0026').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
  clone.querySelector('body').dataset.view='read';clone.querySelector('#editor').classList.remove('open');
  clone.querySelector('#sharePanel').hidden=true;clone.querySelector('#returnButton').remove();
  const status=clone.querySelector('#status');status.textContent='';status.classList.remove('show');
  const html='<!doctype html>\n'+clone.outerHTML;
  const href=URL.createObjectURL(new Blob([html],{type:'text/html;charset=utf-8'}));
  const a=document.createElement('a');a.href=href;a.download='冬日來信.html';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(href),5000);
  notify('已建立保存檔，請在瀏覽器下載項目中查看');
});
window.addEventListener('hashchange',load);
load();
})();

</script>
</body>
</html>

'''

def safe_json(obj: dict) -> str:
    return (json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
            .replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("&", "\\u0026").replace("\u2028", "\\u2028")
            .replace("\u2029", "\\u2029"))


def validate_data(obj: dict) -> dict:
    if not isinstance(obj, dict):
        raise ValueError("Letter data must be an object")
    clean = {}
    for key, max_len in LIMITS.items():
        value = obj.get(key, "")
        if not isinstance(value, str):
            raise ValueError(f"{key} must be text")
        if len(value) > max_len:
            raise ValueError(f"{key} exceeds {max_len} characters; content was not truncated")
        clean[key] = value
    theme = obj.get("theme", "rose")
    if theme not in THEMES:
        raise ValueError("theme must be rose, pine or amber")
    clean["theme"] = theme
    return clean


def normalize_base_url(url: str) -> str:
    parts = urlsplit(url)
    if parts.scheme not in ("https", "http") or not parts.hostname or parts.username or parts.password:
        raise ValueError("base URL must be an absolute HTTP(S) URL without credentials")
    return urlunsplit((parts.scheme, parts.netloc, parts.path or "/", "", ""))


def encode_fragment(obj: dict) -> str:
    raw = json.dumps(validate_data(obj), ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return "#p=" + base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")


def gift_link(obj: dict, base_url: str = DEFAULT_BASE_URL) -> str:
    data = validate_data(obj)
    if not data["message"].strip():
        raise ValueError("Write a message before creating a gift link")
    return normalize_base_url(base_url) + encode_fragment(data)


def build_html(prefill: dict | None = None, base_url: str = DEFAULT_BASE_URL) -> str:
    replacements = {"__INITIAL_JSON__": safe_json(validate_data(prefill or {})),
                    "__APP_CONFIG__": safe_json({"base_url": normalize_base_url(base_url), "version": "3.0"})}
    return re.sub(r"__(?:INITIAL_JSON|APP_CONFIG)__", lambda match: replacements[match.group(0)], TEMPLATE)


def build_guide(base_url: str = DEFAULT_BASE_URL) -> str:
    base = normalize_base_url(base_url)
    example = base + "#" + urlencode({"to": "親愛的你", "from": "寄信的人", "message": "今天也想把一點溫暖帶回家。", "theme": "pine"})
    return f"""✉ 冬日紙箋
我把今天最暖的那一小時，摺進一封信裡。
你想拆哪封？回一個字就好。花、松、燈。

—— 以下留給送禮人 ——
花｜玫瑰色的紙上，壓著一朵小花。它夾在書裡過了冬，偏偏挑你翻到這一頁才開。
松｜拆信時掉出一根松針。我請它替你指路，針尖轉了半圈，停在「有空來坐坐」那一行。
燈｜信紙一展開，桌上便多了一小圈暖光。字只有一行。「回來得再晚，鍋裡也有一碗留給你。」

可選 Python 3.10+ 版，加 --link-only 只顯示網址。一般執行（含 --print-link）會寫入或覆蓋 HTML，預設檔名 qingdaxian_note.html。

冬日紙箋｜給逛小鎮的鄰居

這是一張可自行填寫、送給任何重要之人的電子信紙。
三款紙色：rose 煙粉玫瑰、pine 冬松霧綠、amber 暖燈奶杏。
收信人只要打開成品連結就能閱讀，免登入、免安裝。
店裡購買後，這個常駐入口即可取用；不必等店主回覆。
公開入口也可先預覽。遊戲幣是支持設計，這裡不驗證付款。

入口：{base}

有瀏覽器：打開入口 → 開始寫這封信 → 填正文與自選稱呼 → 寫好了，取得送信連結 → 複製連結帶回家。

不用操作網頁也能填寫：在入口後接 # 與網址編碼的欄位。
{base}#to=收信稱呼&from=落款&message=信件正文&theme=rose

message 必填，最多 900 字。其餘均可省略。
選填：title 標題 36 字、to 收信稱呼 48 字、from 落款 48 字、relation 自選關係稱呼 70 字、together 想一起做的小事 160 字、date 自選日期 40 字。
任何身份與關係都由你自己決定；不填的稱呼、落款、關係、日期不會被自動編造。

每個欄位的值都用標準 URL 編碼。不要把 &、#、+、% 或換行原樣塞進欄位；分別應編碼為 %26、%23、%2B、%25、%0A。保留字段間的 & 和 =。

Python 3 標準庫範例（把示例稱呼與正文換成自己的）：
from urllib.parse import urlencode
data = {{"to": "親愛的你", "from": "寄信的人", "message": "今天也想把一點溫暖帶回家。\\n願你有個好夢。", "theme": "pine"}}
gift = "{base}#" + urlencode(data)
print(gift)

已填好的示例連結：
{example}

將生成的完整 URL 放回你與收信人的聊天，使用 Markdown 連結也可以。收信人點開看到的是信，無需再填表。請親自核對你的稱呼與文字，不要只轉交空白入口。
也可用 qingdaxian_winter_note.py --to '收信稱呼' --from-name '落款' --message '正文' --base-url '{base}' --print-link --output my_letter.html 生成可離線保存的單檔與成品連結。

內容只放在網址 # 後的 fragment，不隨一般網頁 HTTP 請求傳到網站；不設信件資料庫，不使用外部字體、腳本或追蹤。完整連結或保存檔本身含有正文，拿到的人就能看，不是加密信件。發送時請保留整條 URL。
舊版 #p=base64url JSON 連結仍然相容。超長或損壞的連結會顯示錯誤，不會默默裁掉文字。
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="產生冬日信紙與可直接送出的成品連結")
    out = parser.add_mutually_exclusive_group()
    out.add_argument("-o", "--output", help="輸出檔名，預設 qingdaxian_note.html")
    out.add_argument("--link-only", action="store_true", help="只顯示成品網址，不寫入檔案")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--title", default="")
    parser.add_argument("--to", default="")
    parser.add_argument("--relation", default="")
    parser.add_argument("--from-name", default="", dest="from_name")
    parser.add_argument("--message", default="")
    parser.add_argument("--together", default="")
    parser.add_argument("--date", default="")
    parser.add_argument("--theme", choices=sorted(THEMES), default="rose")
    parser.add_argument("--print-fragment", action="store_true")
    parser.add_argument("--print-link", action="store_true")
    parser.add_argument("--guide-output", help="同時輸出此公開網址的 AI 填寫說明")
    args = parser.parse_args()
    if args.link_only and (args.guide_output or args.print_fragment):
        parser.error("--link-only 只顯示網址，請單獨使用。")
    prefill = {"title":args.title,"to":args.to,"relation":args.relation,"from":args.from_name,"message":args.message,"together":args.together,"date":args.date,"theme":args.theme}
    try:
        data = validate_data(prefill)
        base = normalize_base_url(args.base_url)
        link = gift_link(data, base) if (args.print_link or args.link_only) else None
    except ValueError as exc:
        parser.error(str(exc))
    if args.link_only:
        print(link)
        return
    target = Path(args.output or "qingdaxian_note.html").expanduser()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_html(data, base), encoding="utf-8")
    print(f"已生成：{target.resolve()}")
    if args.guide_output:
        guide = Path(args.guide_output).expanduser()
        guide.parent.mkdir(parents=True, exist_ok=True)
        guide.write_text(build_guide(base), encoding="utf-8")
        print(f"已生成：{guide.resolve()}")
    if args.print_fragment:
        print(encode_fragment(data))
    if link:
        print(link)


if __name__ == "__main__":
    main()

