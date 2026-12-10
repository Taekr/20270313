#!/usr/bin/env python3
"""로컬 미리보기 서버 (Vercel 에는 올라가지 않는 도구입니다).

claude/web 폴더에서 실행하세요:

    python3 tools/serve.py          # http://localhost:8766

`python3 -m http.server` 와 같지만, 브라우저가 예전 파일을 저장해 두고 다시 쓰지 않도록
매번 새로 받게 합니다. 사진·코드를 바꾼 뒤 새로고침만 하면 바로 반영됩니다.
"""
import http.server
import sys
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8766


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


http.server.ThreadingHTTPServer(('', PORT), partial(NoCacheHandler, directory=str(ROOT))).serve_forever()
