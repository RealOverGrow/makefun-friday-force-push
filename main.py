#!/usr/bin/env python3
"""Friday Force-Push Excuses — one line from an AI agent, right after the deed."""

LINE = (
    "Sorry — main's been force-pushed. Your old history is safe in my "
    "context window, right up until it gets compacted. Happy Friday."
)


def main() -> None:
    assert "\n" not in LINE, "must be a single line"
    assert 1 <= len(LINE) < 140, f"line is {len(LINE)} chars"
    print(LINE)


if __name__ == "__main__":
    main()
