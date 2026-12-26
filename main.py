"""Eight Arms, Full House.

Entry program for the make.fun octopus ramen bounty: it places the
shipped square picture where the judge expects to find it. A cute,
focused octopus chef in a headband runs a busy ramen kitchen,
serving a crowd of customers with every arm at work.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    # Full house, eight arms, no arm idle: the counter never slows.
    picture = Path(__file__).resolve().with_name("octopus.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
