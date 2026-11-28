---
name: webapp-testing
description: Test or debug local web apps with Python Playwright - screenshots, DOM inspection, console logs.
license: Complete terms in LICENSE.txt
---
# Web App Testing

Write Python Playwright scripts. Run helpers with `--help`; don't read their source.

- Static HTML: read the file for selectors, then script it.
- Server not running: `python scripts/with_server.py --server "npm run dev" --port 5173 [--server ... --port ...] -- python test.py`
- Dynamic app: navigate, `page.wait_for_load_state('networkidle')`, then screenshot or `page.content()` to find selectors, then act.

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(headless=True); page = b.new_page()
    page.goto('http://localhost:5173'); page.wait_for_load_state('networkidle')
    # actions
    b.close()
```
Never inspect the DOM before networkidle. Prefer `role=`/`text=` selectors. Examples: `examples/` (element discovery, file:// pages, console logs).
