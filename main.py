"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = "Fold a spoonful of finely chopped preserved lemon through the steaming noodles so its salty, sun-bright rind cuts the rich broth and lifts a packet bowl to restaurant standard."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
