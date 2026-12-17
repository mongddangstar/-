import re, sys
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')  # 윈도우 콘솔 한글 깨짐 방지
path = sys.argv[1]
html = open(path, encoding='utf-8').read()
rep = re.search(r'id="panel-report".*?(?=<section class="panel" id="panel-questions")', html, re.S).group(0)
ids = set(re.findall(r'id="(src-\d+)"', rep)); hrefs = set(re.findall(r'href="#(src-\d+)"', rep))
print('출처', len(ids), '| 본문에 없는 번호(missing):', sorted(hrefs - ids),
      '| 한 번도 안 쓴 출처(unused):', sorted(ids - hrefs, key=lambda s: int(s[4:])))
print('핵심', len(re.findall(r'class="q [^"]*must"', html)), '/ 전체 질문', len(re.findall(r'class="q ', html)))
for t in ['div', 'table', 'ul', 'ol', 'section']:
    a, b = html.count('<' + t), html.count('</' + t + '>')
    print(t, a, b, '' if a == b else '← 태그 짝 안 맞음')
src = {m[0]: m[1] for m in re.findall(r'<li id="src-(\d+)">.*?href="([^"]+)"', rep)}
bad = [(n, u) for u, n in re.findall(r'<a href="(https?://[^"]+)" target="_blank" rel="noopener">\[(\d+)\]</a>', html) if src.get(n) != u]
print('질문 근거 링크와 출처 번호 불일치:', bad)
if len(sys.argv) > 2:  # 두 번째 인자로 조사결과.txt를 주면, 출처 URL이 조사 결과에 실제로 있었는지 대조한다
    notes = open(sys.argv[2], encoding='utf-8').read()
    print('조사 결과에 없는 URL:', [(n, u) for n, u in sorted(src.items(), key=lambda x: int(x[0])) if u not in notes])
