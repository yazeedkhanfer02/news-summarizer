import requests
from .config import client
from .scraper import fetch_article
from .prompts import build_user_prompt, SYSTEM_PROMPT


def summarize_article(url: str, extra_instruction: str = ""):
    if not url or not url.strip():
        yield "⚠️ No URL provided", ""
        return

    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url

    try:
        title, article_text = fetch_article(url)
    except requests.exceptions.ConnectionError:
        yield "❌ Could not connect to that URL.", ""
        return
    except requests.exceptions.Timeout:
        yield "❌ The page took too long to load.", ""
        return
    except requests.exceptions.HTTPError as e:
        yield f"❌ HTTP Error: {str(e)}", ""
        return
    except Exception as e:
        yield f"❌ Failed to fetch article: {str(e)}", ""
        return

    if not article_text or len(article_text) < 100:
        yield title, "⚠️ Couldn't extract enough text. Try a different article."
        return

    user_prompt = build_user_prompt(title, article_text, extra_instruction)
    title_md = f"### 📄 {title}"

    try:
        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.9,
            max_tokens=300,
            stream=True,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": user_prompt},
            ]
        )

        partial = ""
        for chunk in stream:
            token = chunk.choices[0].delta.content
            if token is not None:
                partial += token
                yield title_md, partial

    except Exception as e:
        yield title_md, f"❌ OpenAI error: {str(e)}"