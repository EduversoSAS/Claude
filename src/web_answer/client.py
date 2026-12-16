"""Web-grounded answers through the Perplexity Agent API (POST /v1/agent)."""

from __future__ import annotations

import os
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

import perplexity
from perplexity import Perplexity

EFFORTS = ("fast", "low", "medium", "high", "xhigh", "ultra")
WEB_SEARCH = {"type": "web_search"}


class WebAnswerError(RuntimeError):
    """A failure the caller can show to a user, never containing the API key."""


@dataclass(frozen=True)
class Source:
    title: str
    url: str


@dataclass(frozen=True)
class Answer:
    text: str
    response_id: str
    model: str
    sources: list = field(default_factory=list)


def _get(obj: Any, name: str, default: Any = None) -> Any:
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def _sources(response: Any) -> list:
    """Collect sources from `search_results` items and URL-citation annotations."""
    found: dict = {}
    for item in _get(response, "output", None) or []:
        kind = _get(item, "type")
        if kind == "search_results":
            for hit in _get(item, "results", None) or []:
                url = _get(hit, "url")
                if url:
                    found.setdefault(url, _get(hit, "title") or url)
        elif kind == "message":
            for part in _get(item, "content", None) or []:
                for note in _get(part, "annotations", None) or []:
                    url = _get(note, "url")
                    if url:
                        found.setdefault(url, _get(note, "title") or url)
    return [Source(title=t, url=u) for u, t in found.items()]


def ask(
    question: str,
    *,
    effort: str | None = "low",
    model: str | None = None,
    tools: Sequence[dict] | None = None,
    previous_response_id: str | None = None,
    client: Perplexity | None = None,
) -> Answer:
    """Ask a question and get an answer grounded in live web search.

    `effort` bundles a model, tools and limits; `model` overrides its default model.
    Pass the returned `response_id` as `previous_response_id` for a follow-up turn.
    """
    if effort is not None and effort not in EFFORTS:
        raise ValueError(f"effort must be one of {', '.join(EFFORTS)}")
    if effort is None and model is None:
        raise ValueError("pass an effort level, a model, or both")
    if client is None:
        if not os.environ.get("PERPLEXITY_API_KEY"):
            raise WebAnswerError(
                "PERPLEXITY_API_KEY is not set. Create a key at https://console.perplexity.ai "
                "and export it in your own terminal."
            )
        client = Perplexity()  # reads PERPLEXITY_API_KEY itself; retries 429/5xx by default

    params: dict = {"input": question}
    if effort is not None:
        params["effort"] = effort
    if model is not None:
        params["model"] = model
    if previous_response_id:
        params["previous_response_id"] = previous_response_id
    # Web search is opt-in with a bare model; effort levels may already enable it.
    chosen_tools = list(tools) if tools is not None else ([WEB_SEARCH] if effort is None else None)
    if chosen_tools:
        params["tools"] = chosen_tools

    try:
        response = client.responses.create(**params)
    except perplexity.AuthenticationError as exc:
        raise WebAnswerError("Perplexity rejected the API key (401). Check or rotate it.") from exc
    except perplexity.RateLimitError as exc:
        raise WebAnswerError("Perplexity rate limit reached (429); try again shortly.") from exc
    except perplexity.APIConnectionError as exc:
        raise WebAnswerError("Could not reach api.perplexity.ai.") from exc
    except perplexity.APIStatusError as exc:
        raise WebAnswerError(f"Perplexity returned HTTP {exc.status_code}.") from exc

    if getattr(response, "status", "completed") != "completed":
        raise WebAnswerError(f"Response did not complete (status: {response.status}).")
    return Answer(
        text=response.output_text,
        response_id=response.id,
        model=response.model,
        sources=_sources(response),
    )
