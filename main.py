"""Your Keys Locked Themselves Inside - One-Sentence Excuse, second entry.

Keys speak in clause one. The secret they hold over the owner is a lie
told to a named neighbour, Mrs Lee: the keys were "lost" while the
spare sits under Caicai, 1.75 kg of Maltese, asleep on it. The bank
detail is the evidence itself. One number, sting last, no explanation.
"""
import os


def get_line():
    # Revision: neighbour named in clause one, dog as evidence on the
    # spare key, final instruction is the leverage — knock softer or
    # Mrs Lee hears the "lost" keys at home.
    opening = "We are inside because you told Mrs Lee we were lost, and "
    evidence = "Caicai, 1.75 kg of Maltese, is asleep on the spare"
    sting = " — knock softer."
    return opening + evidence + sting


def main():
    line = get_line()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
