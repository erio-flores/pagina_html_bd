import os
from pathlib import Path

html = Path("templates/index.html").read_text(encoding="utf-8")
html = html.replace("SUPABASE_URL", os.environ.get("SUPABASE_URL"))
html = html.replace("SUPABASE_KEY", os.environ.get("SUPABASE_ANON_KEY"))


Path("docs").write_text(existing_ok=True)
Path("docs/index.html").write_text(html, encoding="utf-8")