def mutate_words(words):
    mutations = set()

    leet_map = {
        "a": "@",
        "s": "$",
        "o": "0",
        "i": "1",
        "e": "3"
    }

    common_suffixes = ["123", "1234", "!", "@123", "2024", "007"]

    for word in words:
        if not word:
            continue

        # original
        mutations.add(word)

        # lowercase / uppercase / capitalized
        mutations.add(word.lower())
        mutations.add(word.upper())
        mutations.add(word.capitalize())

        # suffixes
        for suf in common_suffixes:
            mutations.add(f"{word}{suf}")

        # leetspeak (single replacement)
        for char, rep in leet_map.items():
            if char in word.lower():
                mutations.add(word.lower().replace(char, rep))

    return sorted(mutations)


def run():
    print("\n[Mutation Engine Test]")
    base = input("Enter base words (comma separated): ").strip()

    if not base:
        print("❌ No input given.")
        return

    base_words = [w.strip() for w in base.split(",") if w.strip()]
    mutated = mutate_words(base_words)

    print(f"\n✅ Generated {len(mutated)} mutated words:\n")
    for w in mutated:
        print(w)
