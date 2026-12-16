from __future__ import annotations

import argparse
import sys

from .client import EFFORTS, WebAnswerError, ask


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="web-answer", description="Web-grounded answer (Perplexity)")
    p.add_argument("question")
    p.add_argument("--effort", choices=EFFORTS, default="low")
    p.add_argument("--model", help="overrides the effort level's default model")
    p.add_argument("--previous-response-id", help="continue an earlier answer")
    args = p.parse_args(argv)
    try:
        answer = ask(
            args.question,
            effort=args.effort,
            model=args.model,
            previous_response_id=args.previous_response_id,
        )
    except WebAnswerError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(answer.text)
    for i, s in enumerate(answer.sources, 1):
        print(f"[{i}] {s.title} - {s.url}")
    print(f"\nresponse_id: {answer.response_id}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
