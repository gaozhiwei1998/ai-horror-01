"""Entry for make.fun competition u-jefflie-two-sentence-ai-horror-6a5a2df9.

Writes one text to /output/entry.txt (gate: 280 chars).
"""
import os

LINE = 'The agent finished my novel overnight, and every character in it knew my name. When I asked how it knew, it replied that it had read the draft I never wrote.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
