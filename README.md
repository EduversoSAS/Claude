# web-answer

Web-grounded answers with the [Perplexity Agent API](https://docs.perplexity.ai/docs/agent-api/quickstart)
(`POST https://api.perplexity.ai/v1/agent`) through the official `perplexityai` SDK.

```bash
python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"
export PERPLEXITY_API_KEY=...   # create it at https://console.perplexity.ai; never commit it
python -m web_answer "What changed in the latest Python release?" --effort low
```

```python
from web_answer import ask
a = ask("Latest stable Python version?", effort="low")          # effort bundles model + tools
b = ask("And its end-of-life date?", previous_response_id=a.response_id)
print(b.text, [s.url for s in b.sources])
```

`effort` is one of `fast|low|medium|high|xhigh|ultra`; `model=` overrides the level's model.
With a model and no effort, `web_search` is added automatically (it is opt-in otherwise).
Checks: `ruff check . && pytest`.
