#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl:
bloom the flavour sachet in hot oil with garlic, instead of dumping it
straight into the water. The line is 173 characters, inside the 180 gate.
"""
import os

ENTRY = "Bloom the flavour sachet in smoking-hot oil with smashed garlic until it crackles, then flood it with the broth — the bowl smells like a night market before the first slurp."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
