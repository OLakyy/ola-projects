# 开源提示词库 · Open-Source Prompt Library

A searchable collection of **3,951** open-source AI video/image generation
prompts across **51 categories**, built for mobile-first browsing:
search by keyword, filter by category and source, one-tap copy.

## Sources (with attribution preserved per entry)

- apimodels prompt libraries: Muse Video, Seedance （即梦）, Kling, GPT Image
- ai-boost image-to-video prompts
- 蓝书 (Lanshu) AI video toolkit prompts
- Cinematic short-film prompt templates

Every entry keeps its original author and source link. This project is an
index and search layer over public open-source collections, not a claim of
authorship over the prompts themselves.

## Engineering notes

- Data ships as a classic script (`window.PROMPTS_DATA`) instead of
  `fetch()`-loaded JSON, because sandboxed iframes block same-origin fetch
  and silently break search. Synchronous init keeps first-screen search
  working on phones.
- Search pre-generates lowercase searchable text (title, full prompt,
  author, category, language) and supports multi-keyword AND matching,
  including Chinese IME composition events.
- Verified queries: “海边” → 19 results, “电影” → 773, “Sora” → 53.
