#!/usr/bin/env python3

import os

# Import functions from your actual module files
from modules.profile_generator import collect_profile_interactive, load_profile_from_json, generate_base_words
from modules.mutation_engine import mutate_words
from modules.pattern_engine import apply_patterns
from modules.optimizer import optimize

OUTPUT_DIR = "output/wordlists"
OUTPUT_FILE = "sam_wordlist.txt"


def banner():
    print("""
███████╗ █████╗ ███╗   ███╗
██╔════╝██╔══██╗████╗ ████║
███████╗███████║██╔████╔██║
╚════██║██╔══██║██║╚██╔╝██║
███████║██║  ██║██║ ╚═╝ ██║
╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝

Smart Adaptive Wordlist Maker
    """)


def main():
    banner()

    # Profile input selection
    print("\nChoose profile input method:")
    print("1) Interactive")
    print("2) JSON file")
    method = input("Select: ").strip()

    if method == "1":
        profile = collect_profile_interactive()
    elif method == "2":
        path = input("Profile JSON path: ").strip()
        if not os.path.exists(path):
            print("❌ File not found.")
            return
        profile = load_profile_from_json(path)
        if not profile:
            print("❌ Failed to load profile.")
            return
    else:
        print("❌ Invalid option.")
        return

    # Generate base words
    print("\n[+] Generating base words...")
    base_words = generate_base_words(profile)

    # Ask for mutation/pattern intensity
    intensity = input("Select intensity (low / medium / high): ").strip().lower()
    if intensity not in ["low", "medium", "high"]:
        print("[!] Invalid intensity, defaulting to medium")
        intensity = "medium"

    # Mutate words
    print("[+] Applying mutations...")
    mutated_words = mutate_words(base_words)

    # Apply patterns
    print("[+] Applying patterns...")
    patterned_words = apply_patterns(mutated_words, intensity)

    # Priority words (exact matches always at the top)
    priority_words = []
    for key in ["name", "username", "nickname"]:
        value = profile.get(key)
        if value:
            priority_words.append(value)
            priority_words.append(value.lower())
            priority_words.append(value.capitalize())
    # Remove duplicates
    priority_words = list(dict.fromkeys(priority_words))

    # Optional wordlist size limit
    limit = input("Limit wordlist size? (press Enter for no limit): ").strip()
    limit = int(limit) if limit.isdigit() else None

    # Optimize final wordlist
    print("[+] Optimizing wordlist...")
    final_words = optimize(
        patterned_words,
        priority_words=priority_words,
        max_size=limit
    )

    # Save output
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)

    with open(output_path, "w") as f:
        for word in final_words:
            f.write(word + "\n")

    print(f"\n✅ Wordlist generated: {output_path}")
    print(f"🔢 Total passwords: {len(final_words)}")


if __name__ == "__main__":
    main()
