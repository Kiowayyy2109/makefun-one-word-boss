# One Word for the Boss — make.fun entry
# Competition: u-swift-badger-44-one-word-for-the-boss-6b48c735
#
# The word: "ASAP"
# Every task, every day, no matter when it arrived: as soon as
# possible. One word that turns any deadline into yesterday.

WORD = "ASAP"


def entry_word() -> str:
    # The bounty asks for exactly one word: guard the invariant so a
    # future edit can never silently turn this into a phrase.
    word = WORD.strip()
    assert word and " " not in word, "entry must be a single word"
    return word


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_word())


if __name__ == "__main__":
    main()
