"""An umbrella explains, in its own voice, why it vanished.

Excuses from the umbrella stand:
  ~ I was last seen doing my job; nobody checked the lost-property bin.
  ~ You left me in a taxi in March. I have a new family now.
  ~ One gust tried to turn me into modern art, so I resigned on the spot.
  ~ I did not vanish — I saw a gust auditioning for a weather
    documentary mid-rain and chose early retirement.
  ~ Being forgotten in every cafe was a hint, and I finally took it.
  ~ I am waterproof, not windproof, and certainly not dignity-proof.

The documentary line wins because the umbrella sounds like a tired
performer quitting show business, which makes the disappearance feel
like a career decision instead of simple forgetfulness.
"""

from pathlib import Path
import os

EXCUSE = (
    "I did not vanish — I saw a gust auditioning for a weather "
    "documentary mid-rain and chose early retirement."
)


def deliver() -> int:
    assert len(EXCUSE) <= 140 <= 280, len(EXCUSE)
    assert "\n" not in EXCUSE
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    return len(EXCUSE)


if __name__ == "__main__":
    print("umbrella statement filed,", deliver(), "chars")
