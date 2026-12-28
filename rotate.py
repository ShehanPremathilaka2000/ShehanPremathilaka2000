"""Refresh only the marked parts of the profile, once per Colombo calendar day."""
from datetime import date, datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from html import escape
import json

root = Path(__file__).resolve().parent
questions = json.loads((root / 'questions.json').read_text(encoding='utf8'))
jokes = json.loads((root / 'jokes/captions.json').read_text(encoding='utf8'))

def render(text, day):
    offset = (day - date(2026, 12, 28)).days
    title, answer = questions[offset % len(questions)]
    index = offset % len(jokes)
    card = f'jokes/{index+1:02}.gif'
    if not (root / card).is_file():
        raise FileNotFoundError(card)
    parts = {
        'question': f'<details>\n<summary><strong>{escape(title)}</strong></summary>\n\n{answer}\n\n</details>',
        'joke': f'<img src="./{card}" width="100%" alt="{escape(jokes[index])}" />'
    }
    for name, content in parts.items():
        start, end = f'<!-- {name} -->', f'<!-- /{name} -->'
        if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
            raise ValueError(f'Check README markers for {name}')
        text = text.split(start)[0] + start + '\n' + content + '\n' + end + text.split(end)[1]
    return text

if __name__ == '__main__':
    path = root / 'README.md'
    original = path.read_text(encoding='utf8')
    updated = render(original, datetime.now(ZoneInfo("Asia/Colombo")).date())
    if original != updated:
        path.write_text(updated, encoding='utf8')
