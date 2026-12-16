import pytest

from web_answer import WebAnswerError, ask


class FakeResponses:
    def __init__(self, response):
        self.response, self.calls = response, []

    def create(self, **kw):
        self.calls.append(kw)
        return self.response


class FakeClient:
    def __init__(self, response):
        self.responses = FakeResponses(response)


class Resp:
    id, model, status, output_text = "resp_1", "m", "completed", "hola"
    output = (
        {"type": "search_results", "results": [{"title": "A", "url": "https://a.test"}]},
        {"type": "message", "content": [{"annotations": [{"url": "https://b.test"}]}]},
    )


def test_ask_sends_effort_and_reads_sources():
    c = FakeClient(Resp())
    a = ask("q", effort="low", client=c)
    assert c.responses.calls == [{"input": "q", "effort": "low"}]
    assert a.text == "hola" and [s.url for s in a.sources] == ["https://a.test", "https://b.test"]


def test_model_only_enables_web_search():
    c = FakeClient(Resp())
    ask("q", effort=None, model="x/y", client=c)
    assert c.responses.calls[0]["tools"] == [{"type": "web_search"}]


def test_missing_key(monkeypatch):
    monkeypatch.delenv("PERPLEXITY_API_KEY", raising=False)
    with pytest.raises(WebAnswerError):
        ask("q")


def test_bad_effort():
    with pytest.raises(ValueError):
        ask("q", effort="max", client=FakeClient(Resp()))
