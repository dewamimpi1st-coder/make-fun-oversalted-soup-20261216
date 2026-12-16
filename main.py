"""Write the oversalted-soup rescue plan to entry.txt.

Deterministic, standard library only. The output directory comes from
MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os
from pathlib import Path

STEPS = (
    "Ladle one-third of the soup into a container; freeze it later as seasoned stock.",
    "Top the pot up with the same volume of hot water and 300 g frozen peas or mixed vegetables.",
    "Simmer 6 minutes, then taste.",
    "Still too salty? Ladle out another 500 ml, replace it with 500 ml hot water, and simmer 2 minutes.",
    "Stir in 1 teaspoon lemon juice or vinegar and 1 tablespoon butter or olive oil. Serve with unsalted bread.",
)

WHY = (
    "Why it works: removing salty broth and diluting is the only real fix; "
    "acid and fat soften what remains, and freezing wastes nothing."
)


def build_entry() -> str:
    numbered = [f"{i}. {step}" for i, step in enumerate(STEPS, start=1)]
    return "\n".join([*numbered, WHY]) + "\n"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
