def apply_patterns(words, intensity="medium"):
    results = set()

    years = ["1990", "1995", "1999", "2000", "2001", "2020", "2022", "2023", "2024"]
    numbers = ["1", "12", "123", "1234", "007"]
    specials = ["!", "@", "#", "_", "."]

    # Control scale
    if intensity == "low":
        years = years[:3]
        numbers = numbers[:2]
        specials = specials[:2]
    elif intensity == "high":
        years += ["1985", "1988", "1992"]
        numbers += ["69", "786", "111"]
        specials += ["$", "%"]

    for word in words:
        results.add(word)

        for y in years:
            results.add(f"{word}{y}")

        for n in numbers:
            results.add(f"{word}{n}")

        for s in specials:
            results.add(f"{word}{s}")
            for n in numbers:
                results.add(f"{word}{s}{n}")

    return sorted(results)


def run():
    print("\n[Pattern Engine Test]")
    base = input("Enter words (comma separated): ").strip()
    intensity = input("Intensity (low/medium/high): ").strip().lower()

    if intensity not in ["low", "medium", "high"]:
        intensity = "medium"

    words = [w.strip() for w in base.split(",") if w.strip()]
    patterned = apply_patterns(words, intensity)

    print(f"\n✅ Generated {len(patterned)} pattern-based words:\n")
    for w in patterned:
        print(w)
