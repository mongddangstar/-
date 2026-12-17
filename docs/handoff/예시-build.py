import sys, os
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')  # 윈도우 콘솔 한글 깨짐 방지
OUT = sys.argv[1]
# ── 강조색 (부록 A에서 고른다) ──
ACCENT, ACCENT_SOFT = '#1f4e8c', '#e5edf8'          # 라이트
ACCENT_DK, ACCENT_SOFT_DK, TAB_TEXT_DK = '#a6c3ee', '#121b2b', '#0b1426'  # 다크
TITLE = '가상벤처스 홍길동 브리핑'   # <title>, 2~4단어
DATE = '2026-12-07'
H1 = '가상벤처스 홍길동 대표 (가상 예시)'
SUBTITLE = '이 페이지는 구성요소를 보여 주는 가상 예시입니다. 회사·인물·수치·출처는 모두 지어낸 것입니다'
CHIPS = ['취재원: 홍길동 대표(가상)']
OWN = ' <span class="own">자사</span>'               # {{소속매체}} 기사 표시

SRC = [  # (설명, URL) — 조사 결과에 나온 URL 그대로. 번호는 순서대로 1부터
 ('가상경제, 가상벤처스 1,000억 펀드 결성 추진, 2026-11', 'https://example.com/news/1'),
 ('가상일보' + OWN + ', 가상벤처스 홍길동 대표 인터뷰, 2026-09', 'https://example.com/news/2'),
 ('가상투자공사, 2026년 2차 출자사업 선정 결과(공고)', 'https://example.com/notice/3'),
 ('가상경제, 포트폴리오 A사 상장 첫날 급락, 2026-10', 'https://example.com/news/4'),
 ('가상벤처스 홈페이지, 팀 소개', 'https://example.com/team'),
 ('가상신문, 벤처펀드 결성 지연 실태(기사 매칭 추정)', 'https://example.com/news/6'),
]
U = {i+1: u for i, (t, u) in enumerate(SRC)}
def r(*ns):   # 보고서 탭 각주(페이지 안 점프)
    return ' '.join(f'<sup class="ref"><a href="#src-{n}">[{n}]</a></sup>' for n in ns)
def ext(*ns): # 질문지 근거(원문 링크)
    return ' '.join(f'<a href="{U[n]}" target="_blank" rel="noopener">[{n}]</a>' for n in ns)
def q(cat, must, text, tag, pri, ns, follow=None, extra_tag=None):
    cls = f'q cat{cat}' + (' must' if must else '')
    req = '<span class="tag req">핵심</span>' if must else ''
    et = f'<span class="tag">{extra_tag}</span>' if extra_tag else ''
    pr = '<span class="pri high">상</span>' if pri == 'h' else '<span class="pri mid">중</span>'
    fl = f'<p class="follow">↳ {follow}</p>' if follow else ''
    return (f'\n    <div class="{cls}"><p class="qtext">{text}</p>{fl}<div class="qmeta">'
            f'{et}{req}<span class="tag">{tag}</span>{pr}<span class="basis">근거: {ext(*ns)}</span></div></div>')
def head(c, t):
    return f'\n\n    <div class="qcat-head"><span class="bar" style="background:var(--c{c})"></span><h2>{t}</h2></div>'

# ── 보고서 탭 본문 (카드들) ──
report = f'''
    <div class="card hl">
      <h2><span class="dot"></span>⭐ 한눈에</h2>
      <ul class="tight">
        <li><b>누구인가</b>: 가상벤처스 창업자이자 대표펀드매니저입니다. 2019년 회사를 세웠습니다 {r(5)}</li>
        <li><b>지금 무슨 일</b>: 1,000억 펀드를 결성하는 중이고, 12월 말이 시한입니다 {r(1)}</li>
        <li><b>왜 중요한가</b>: 올해 출자사업에서 한 곳은 붙고 한 곳은 떨어졌습니다 {r(3)}. 포트폴리오 A사는 상장 첫날 공모가를 밑돌았습니다 {r(4)}</li>
      </ul>
      <p class="warn"><b>혼동 주의</b>: '가상인베스트먼트'는 이름만 비슷한 다른 회사입니다. 홍 대표의 직함은 기사에 따라 '대표'와 '사장'으로 엇갈려 첫 질문으로 확인합니다 {r(2, 5)}.</p>
    </div>

    <div class="card hl">
      <h2><span class="dot"></span>⭐ 후속 취재 거리</h2>
      <div class="tbl-wrap"><table class="rt">
        <tr><th style="width:20%">사안</th><th style="width:14%">시점</th><th>확인할 것</th><th style="width:24%">기사 각도(예시)</th></tr>
        <tr><td><b>펀드 결성</b></td><td>12월 말</td><td>최종 결성액과 민간 출자자 구성 {r(1)}</td><td>"가상벤처스, 1,000억 펀드 닻 올렸다"</td></tr>
        <tr><td><b>A사 회수</b></td><td>2027년 1분기</td><td>보호예수 해제 뒤 매도 계획 {r(4)}</td><td>"상장 첫날 급락, VC 회수 전략은"</td></tr>
      </table></div>
    </div>

    <div class="card">
      <h2><span class="dot"></span>인물: 홍길동 대표</h2>
      <div class="timeline">
        <div class="tl-item"><div class="tl-date">2019</div><div class="tl-body">가상벤처스 설립 {r(5)}</div></div>
        <div class="tl-item"><div class="tl-date">2026.9</div><div class="tl-body">"회수 시장이 열려야 투자도 산다"고 말했습니다 {r(2)}</div></div>
        <div class="tl-item"><div class="tl-date">2026.11</div><div class="tl-body">1,000억 펀드 결성 추진 보도 {r(1)}</div></div>
      </div>
      <p class="def"><b>용어</b>: 대표펀드매니저는 펀드 운용을 책임지는 사람으로, 바뀌면 출자자 동의가 필요합니다.</p>
    </div>

    <div class="card">
      <h2><span class="dot"></span>펀드·출자사업</h2>
      <div class="tbl-wrap"><table class="rt">
        <tr><th>출자사업</th><th>분야</th><th>결과</th><th>비고</th></tr>
        <tr><td>가상투자공사 2차</td><td>딥테크</td><td><span class="vd ok">선정</span></td><td>출자 300억 {r(3)}</td></tr>
        <tr><td>가상연금 블라인드</td><td>중형</td><td><span class="vd no">탈락</span></td><td>사유 미공개 {r(3)}</td></tr>
        <tr><td>1,000억 펀드</td><td>딥테크</td><td><span class="vd part">결성 중</span></td><td>시한 12월 말 {r(1)}</td></tr>
      </table></div>
      <p class="note"><b>미확인</b>: 민간 출자자 명단은 공개 자료로 확인하지 못했습니다. 업계 전반의 결성 지연은 보도가 있습니다(추정) {r(6)}.</p>
    </div>
'''
# 표 배지: <span class="vd ok">선정</span> <span class="vd no">탈락</span> <span class="vd part">결성 중</span>
# 타임라인: <div class="timeline"><div class="tl-item"><div class="tl-date">2026.7</div><div class="tl-body">... {r(1)}</div></div></div>

# ── 질문지 탭 ──
qs = '\n    <p class="note"><span class="tag req">핵심</span>은 꼭 물을 것, [번호]는 근거 기사(보고서 탭 하단과 같은 번호)입니다. ↳ 줄은 답변에 이어 던질 질문입니다. 권장 순서: 본인 이야기 → 펀드 → 회수 → 업계.</p>'
qs += head(2, '① 본인')
qs += q(2, False, '기사마다 대표, 사장으로 다르게 나옵니다. <b>정확한 직함과 담당 펀드</b>는 무엇입니까?', '확인형', 'm', [2, 5])
qs += head(1, '② 펀드 결성')
qs += q(1, True, '1,000억 펀드는 <b>12월 말까지 결성을 마칩니까?</b> 지금까지 확약받은 금액은 얼마입니까?', '확인형 압박', 'h', [1], follow='시한을 넘기면 출자기관과 연장 협의를 합니까?')
qs += q(1, False, '한 곳은 선정되고 한 곳은 탈락했습니다. <b>두 심사에서 평가가 갈린 지점</b>은 무엇이라고 보십니까?', '모순 병치', 'm', [3])
qs += head(4, '③ 회수')
qs += q(4, True, 'A사가 상장 첫날 공모가를 밑돌았습니다. <b>보호예수가 풀리면 어떻게 하실 계획입니까?</b>', '시나리오', 'h', [4], extra_tag='12월 신규')
qs += head(3, '④ 업계')
qs += q(3, False, '결성 지연이 업계 전반의 문제라는 보도가 있습니다. <b>정책자금이 풀어야 할 매듭</b>은 무엇입니까?', '개방·심층', 'm', [6])

# ── 이하 수정하지 않는다 ──
qs += ('\n\n    <div class="card" style="margin-top:20px;">\n      <h2><span class="dot"></span>출처</h2>\n'
       f'      <p class="src" style="margin-top:0;">질문 근거 링크는 각 질문 아래에 있습니다. 전체 출처 [1]~[{len(SRC)}]은 보고서 탭 하단에 있습니다.</p>\n    </div>')
lis = ''.join(f'\n        <li id="src-{i+1}"><span class="n">[{i+1}]</span> {t}. <a href="{u}" target="_blank" rel="noopener">링크</a></li>'
              for i, (t, u) in enumerate(SRC))
report += f'''
    <div class="card">
      <h2><span class="dot"></span>출처</h2>
      <p class="src" style="margin-top:0;">조사는 검색 결과 요약을 바탕으로 했습니다. (추정) 표시 출처는 기사 매칭이 불확실하니 원문을 확인하세요.</p>
      <ol class="srclist">{lis}
      </ol>
    </div>
'''
CSS = '''<style>
  :root {
    --bg: #f6f7f9; --card: #ffffff; --text: #1a1d21; --muted: #5b6470;
    --line: #e5e8ec; --accent: __A__; --accent-soft: __AS__;
    --chip: #eef1f5; --chip-text: #47505c;
    --c1: #d64545; --c2: #2f8f5b; --c3: #b9791f; --c4: #6b46c1; --c5: #1f7a8c; --c6: #8a8f98;
    --pri: #d64545;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #14171b; --card: #1c2026; --text: #e9edf2; --muted: #9aa4b1;
      --line: #2b313a; --accent: __AD__; --accent-soft: __ASD__;
      --chip: #262c35; --chip-text: #aab4c1;
    }
  }
  :root[data-theme="dark"] {
    --bg: #14171b; --card: #1c2026; --text: #e9edf2; --muted: #9aa4b1;
    --line: #2b313a; --accent: __AD__; --accent-soft: __ASD__;
    --chip: #262c35; --chip-text: #aab4c1;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans KR", sans-serif;
    line-height: 1.6; -webkit-text-size-adjust: 100%; }
  .wrap { max-width: 720px; margin: 0 auto; padding: 0 16px 64px; }
  header.hero { padding: 20px 2px 16px; background: linear-gradient(180deg, var(--accent-soft), transparent); }
  .kicker { font-size: 12px; letter-spacing: .04em; color: var(--accent); font-weight: 700; }
  h1.title { font-size: 22px; margin: 6px 0 4px; line-height: 1.3; word-break: keep-all; }
  .subtitle { font-size: 14px; color: var(--muted); margin: 0; }
  .meta-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; }
  .meta-chip { font-size: 12px; background: var(--chip); color: var(--chip-text); padding: 4px 10px; border-radius: 999px; }
  .tabs { position: sticky; top: 0; z-index: 20; display: flex; gap: 6px; padding: 10px 0;
    background: color-mix(in srgb, var(--bg) 88%, transparent); backdrop-filter: blur(8px); border-bottom: 1px solid var(--line); }
  .tab-btn { flex: 1; appearance: none; border: 1px solid var(--line); background: var(--card); color: var(--muted);
    font-weight: 700; font-size: 15px; padding: 11px 8px; border-radius: 12px; cursor: pointer; transition: .15s; }
  .tab-btn[aria-selected="true"] { background: var(--accent); color: #fff; border-color: var(--accent); }
  :root[data-theme="dark"] .tab-btn[aria-selected="true"] { color: __TD__; }
  @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .tab-btn[aria-selected="true"] { color: __TD__; } }
  section.panel { display: none; padding: 16px 0 0; }
  section.panel.active { display: block; }
  .card { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 15px 16px; margin-bottom: 14px; }
  .card.hl { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }
  .card h2 { font-size: 16px; margin: 0 0 10px; display: flex; align-items: center; gap: 8px; }
  .card h2 .dot { width: 9px; height: 9px; border-radius: 3px; background: var(--accent); flex: none; }
  .card h3 { font-size: 13.5px; margin: 13px 0 5px; color: var(--accent); font-weight: 700; }
  .card p { margin: 6px 0; font-size: 14.5px; }
  ul.tight, ol.tight { margin: 6px 0; padding-left: 18px; }
  ul.tight li, ol.tight li { margin: 5px 0; font-size: 14.5px; }
  .src { font-size: 12px; color: var(--muted); margin-top: 10px; }
  sup.ref a { color: var(--accent); text-decoration: none; font-weight: 700; font-size: 12px; display: inline-block; padding: 1px 5px; }
  .flag { color: var(--c3); font-weight: 700; font-size: 12px; }
  .own { font-size: 10.5px; font-weight: 700; padding: 1px 6px; border-radius: 6px; background: var(--chip); color: var(--chip-text); margin-left: 4px; }
  .def { background: var(--accent-soft); border-radius: 10px; padding: 10px 12px; margin: 8px 0; font-size: 14px; }
  .warn { background: #fbe9e7; border-radius: 10px; padding: 10px 12px; margin: 8px 0; font-size: 13.5px; color: #7a2318; }
  :root[data-theme="dark"] .warn { background: #2c1512; color: #f0b9ae; }
  @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .warn { background: #2c1512; color: #f0b9ae; } }
  .vd { font-size: 11px; font-weight: 700; padding: 2px 7px; border-radius: 6px; color: #fff; white-space: nowrap; }
  .vd.no { background: #c0392b; } .vd.part { background: #b9791f; } .vd.ok { background: #2f8f5b; }
  .timeline { position: relative; margin: 4px 0 0; padding-left: 16px; }
  .timeline::before { content: ""; position: absolute; left: 4px; top: 4px; bottom: 4px; width: 2px; background: var(--line); }
  .tl-item { position: relative; padding: 0 0 12px 4px; }
  .tl-item::before { content: ""; position: absolute; left: -15px; top: 5px; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
  .tl-date { font-size: 12px; font-weight: 700; color: var(--accent); }
  .tl-body { font-size: 14px; }
  .qcat-head { display: flex; align-items: center; gap: 8px; margin: 20px 2px 8px; }
  .qcat-head .bar { width: 4px; height: 18px; border-radius: 2px; flex: none; }
  .qcat-head h2 { font-size: 15px; margin: 0; }
  .q { background: var(--card); border: 1px solid var(--line); border-left-width: 4px; border-radius: 12px; padding: 12px 13px; margin-bottom: 10px; }
  .q.must { box-shadow: 0 0 0 2px var(--accent) inset; }
  .q .qtext { font-size: 15px; font-weight: 600; margin: 0 0 8px; }
  .q .follow { font-size: 13px; color: var(--muted); margin: -2px 0 8px; }
  .q .qmeta { display: flex; flex-wrap: wrap; gap: 6px 8px; align-items: center; }
  .tag { font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 6px; background: var(--accent-soft); color: var(--accent); }
  .tag.req { background: var(--accent); color: var(--card); }
  .pri { font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 999px; color: #fff; }
  .pri.high { background: var(--pri); } .pri.mid { background: #b9791f; }
  .basis { font-size: 12px; color: var(--muted); }
  .basis a { color: var(--accent); text-decoration: none; display: inline-block; padding: 2px 7px; margin: -2px 0; }
  .cat1 { border-left-color: var(--c1); } .cat2 { border-left-color: var(--c2); } .cat3 { border-left-color: var(--c3); }
  .cat4 { border-left-color: var(--c4); } .cat5 { border-left-color: var(--c5); } .cat6 { border-left-color: var(--c6); }
  .note { font-size: 12.5px; color: var(--muted); background: var(--chip); border-radius: 10px; padding: 10px 12px; margin: 10px 0 0; }
  .srclist { list-style: none; padding: 0; margin: 6px 0 0; }
  .srclist li { font-size: 12.5px; margin: 8px 0; padding-left: 32px; position: relative; }
  .srclist li .n { position: absolute; left: 0; top: 0; font-weight: 700; color: var(--accent); }
  .srclist li a { color: var(--accent); text-decoration: none; word-break: break-all; display: inline-block; padding: 3px 0; }
  .foot { text-align: center; font-size: 12px; color: var(--muted); margin-top: 22px; }
  table.rt { width: 100%; border-collapse: collapse; font-size: 12.5px; margin: 8px 0 2px; min-width: 520px; }
  table.rt th, table.rt td { border: 1px solid var(--line); padding: 6px 7px; text-align: left; vertical-align: top; }
  table.rt th { background: var(--chip); color: var(--chip-text); font-weight: 700; }
  .tbl-wrap { overflow-x: auto; }
</style>'''.replace('__A__', ACCENT).replace('__AS__', ACCENT_SOFT).replace('__AD__', ACCENT_DK)\
          .replace('__ASD__', ACCENT_SOFT_DK).replace('__TD__', TAB_TEXT_DK)
nq = qs.count('class="q ')
chips = ''.join(f'\n      <span class="meta-chip">{c}</span>' for c in CHIPS + [f'질문 {nq}개', f'출처 {len(SRC)}개'])
html = f'''<!doctype html>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{TITLE}</title>
{CSS}
<div class="wrap">
  <header class="hero">
    <div class="kicker">취재 브리핑 · {DATE}</div>
    <h1 class="title">{H1}</h1>
    <p class="subtitle">{SUBTITLE}</p>
    <div class="meta-row">{chips}
    </div>
  </header>
  <nav class="tabs" role="tablist">
    <button class="tab-btn" id="tab-report" role="tab" aria-selected="true" aria-controls="panel-report" onclick="showTab('report')">📋 보고서</button>
    <button class="tab-btn" id="tab-questions" role="tab" aria-selected="false" aria-controls="panel-questions" onclick="showTab('questions')">❓ 질문지</button>
  </nav>
  <section class="panel active" id="panel-report" role="tabpanel" aria-labelledby="tab-report">
{report}
  </section>
  <section class="panel" id="panel-questions" role="tabpanel" aria-labelledby="tab-questions">{qs}
  </section>
  <p class="foot">취재원 인터뷰 준비 도구 · 공개 자료 기반 · {DATE}</p>
</div>
<script>
  function showTab(which) {{
    var isReport = which === 'report';
    document.getElementById('panel-report').classList.toggle('active', isReport);
    document.getElementById('panel-questions').classList.toggle('active', !isReport);
    document.getElementById('tab-report').setAttribute('aria-selected', isReport);
    document.getElementById('tab-questions').setAttribute('aria-selected', !isReport);
    window.scrollTo({{ top: 0, behavior: 'smooth' }});
  }}
</script>
'''
os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)   # reports/ 폴더가 없으면 만든다
open(OUT, 'w', encoding='utf-8').write(html)
print('questions', nq, 'sources', len(SRC))
