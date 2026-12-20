"""Pants Are Still a Rumor — one-line text from an alarm clock after the fifth snooze."""

import os

# 118 characters: the five-minute lie, the theoretical coffee, the missing pants.
TEXT = "Congratulations: your 'five more minutes' has lasted 45, your coffee is theoretical, and your pants are still a rumor."


def main():
    os.makedirs(os.environ['MAKEFUN_OUTPUT_DIR'], exist_ok=True)
    with open(os.path.join(os.environ['MAKEFUN_OUTPUT_DIR'], 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(TEXT)


if __name__ == '__main__':
    main()
