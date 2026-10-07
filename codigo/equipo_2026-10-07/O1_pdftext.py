import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
out = "\n".join((p.extract_text() or "") for p in r.pages)
open(sys.argv[2], "w", encoding="utf-8").write(out)
print(len(r.pages), len(out))
