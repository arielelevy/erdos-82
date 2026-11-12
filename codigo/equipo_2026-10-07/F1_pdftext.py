import sys
from pypdf import PdfReader
for path in sys.argv[1:]:
    r = PdfReader(path)
    out = path.rsplit('.', 1)[0] + '.txt'
    with open(out, 'w', encoding='utf-8') as f:
        for i, p in enumerate(r.pages):
            f.write(f"\n=== page {i+1} ===\n")
            f.write(p.extract_text() or '')
    print(out, len(r.pages), 'pages')
