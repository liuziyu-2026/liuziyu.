#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')
NOTICE = (ROOT / 'NOTICE.md').read_text(encoding='utf-8')

required = {
    'meta author': '<meta name="author" content="刘子裕">',
    'meta ai': '<meta name="ai-collaborator" content="豆包">',
    'visible seal': 'id="zq-author-seal"',
    'native guard flag': 'window.__ZQ_AUTHORIZED__',
    'seal text': '作者 刘子裕 × 豆包',
}

missing = [name for name, needle in required.items() if needle not in INDEX]
if missing:
    raise SystemExit('AUTHORSHIP CHECK FAILED: missing ' + ', '.join(missing))

for name in ('刘子裕', '豆包'):
    if name not in NOTICE:
        raise SystemExit('AUTHORSHIP CHECK FAILED: NOTICE.md missing ' + name)

print('Authorship guard passed: 刘子裕 × 豆包')
