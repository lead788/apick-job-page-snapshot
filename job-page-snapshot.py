#!/usr/bin/env python3
"""링크드인 채용공고 요약 — 채용공고 URL 의 직무·회사·지역·게시일을 표로 모아 채용 시장 동향을 봅니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
