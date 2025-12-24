import json
import os

def load_profile_from_json(path):
    try:
        with open(path, "r") as f:
            data = json.load(f)
        return data
    except Exception as e:
        print(f"❌ Failed to load profile file: {e}")
        return None


def collect_profile_interactive():
    print("\n[Profile Input]")
    profile = {}

    profile["name"] = input("Name: ").strip()
    profile["username"] = input("Username: ").strip()
    profile["nickname"] = input("Nickname (optional): ").strip()
    profile["year"] = input("Birth year (optional): ").strip()
    profile["keywords"] = input("Keywords (comma separated): ").strip()
    profile["location"] = input("Location / Org (optional): ").strip()

    return profile


def generate_base_words(profile):
    words = set()

    name = profile.get("name", "")
    username = profile.get("username", "")
    nickname = profile.get("nickname", "")
    year = profile.get("year", "")
    location = profile.get("location", "")
    keywords = profile.get("keywords", "")

    base_items = [name, username, nickname, location]

    for item in base_items:
        if item:
            words.add(item)
            words.add(item.lower())
            words.add(item.capitalize())

    if year:
        for item in base_items:
            if item:
                words.add(f"{item}{year}")

    if keywords:
        for key in keywords.split(","):
            key = key.strip()
            if not key:
                continue
            words.add(key)
            words.add(key.lower())
            words.add(key.capitalize())
            if name:
                words.add(f"{name}{key}")
                words.add(f"{key}{name}")

    return sorted(words)


def run():
    print("\n[Profile-Based Wordlist Generator]")
    print("1) Interactive input")
    print("2) Load profile from JSON file")

    choice = input("Choose option: ").strip()

    if choice == "1":
        profile = collect_profile_interactive()
    elif choice == "2":
        path = input("Enter JSON profile path: ").strip()
        if not os.path.exists(path):
            print("❌ File not found.")
            return
        profile = load_profile_from_json(path)
        if not profile:
            return
    else:
        print("❌ Invalid choice.")
        return

    base_words = generate_base_words(profile)

    print(f"\n✅ Generated {len(base_words)} base words:\n")
    for w in base_words:
        print(w)

    print("\n(Profile engine completed — no mutations yet)\n")
