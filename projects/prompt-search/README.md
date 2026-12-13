# Prompt search (mobile-first)

The search layer behind the 3,951-entry open-source prompt library,
reduced to a dependency-free demo with sample data.

Key engineering choice: data loads as a classic script
(`window.PROMPTS_DATA`), **not** `fetch()` JSON — sandboxed iframes block
same-origin fetch and search silently returns nothing. Synchronous init
keeps the first screen searchable on phones.

Features: multi-keyword AND search over title/prompt/author/category,
Chinese IME composition handling, category filter, one-tap copy.
Open `index.html` in a browser.
