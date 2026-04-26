import requests
import json
import os
import random
import time

RANKS = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]

# ── Fish list ──────────────────────────────────────────────────────────────────

def fetch_fish(ancestor_id, count=50, page=1):
    """Fetch fish species with common names from iNaturalist."""
    r = requests.get("https://api.inaturalist.org/v1/taxa", params={
        "taxon_id": ancestor_id,
        "rank": "species",
        "per_page": count,
        "page": page,
        "locale": "en",
        "preferred_place_id": 1,
        "order": "observations_count",
        "order_by": "desc"
    }, timeout=30)

    fish = []
    for t in r.json().get("results", []):
        common = t.get("preferred_common_name")
        if common:
            fish.append({"common": common, "scientific": t["name"], "id": t["id"]})
    return fish


def build_fish_list():
    """Fetch a fresh randomised fish list and save it to fish_list.json."""
    all_fish = []
    all_fish += fetch_fish(47178, count=100, page=random.randint(1, 5))  # bony fish
    all_fish += fetch_fish(47273, count=50,  page=random.randint(1, 3))  # sharks & rays

    seen = set()
    unique = []
    for f in all_fish:
        if f["id"] not in seen:
            seen.add(f["id"])
            unique.append(f)

    os.makedirs("fishlib", exist_ok=True)
    with open("fishlib/fish_list.json", "w") as fp:
        json.dump(unique, fp, indent=2)    

    return unique


def load_fish():
    """Load the fish list from fish_list.json."""
    with open("fish_list.json") as f:
        return json.load(f)

# ── Taxonomy ───────────────────────────────────────────────────────────────────

def get_taxonomy_by_id(taxon_id):
    """Fetch full taxonomy dict for a fish by its iNaturalist ID."""
    r = requests.get(f"https://api.inaturalist.org/v1/taxa/{taxon_id}", timeout=5)
    taxon = r.json()["results"][0]

    taxonomy = {}
    for ancestor in taxon.get("ancestors", []):
        rank = ancestor.get("rank")
        if rank in RANKS:
            taxonomy[rank] = ancestor["name"]
    taxonomy["species"] = taxon["name"]
    return taxonomy


def compare_taxonomy(guess_id, mystery_id):
    """Print a rank-by-rank comparison between the guessed and mystery fish."""
    guess_tax = get_taxonomy_by_id(guess_id)
    mystery_tax = get_taxonomy_by_id(mystery_id)

    print(f"\n  {'RANK':<12} {'YOUR GUESS':<25} MATCH")
    print(f"  {'-' * 50}")
    for rank in RANKS:
        guess_val = guess_tax.get(rank, "?")
        mystery_val = mystery_tax.get(rank, "?")
        match = "✅" if guess_val == mystery_val else "❌"
        print(f"  {rank:<12} {guess_val:<25} {match}")

    return guess_tax, mystery_tax

# ── Lookup ─────────────────────────────────────────────────────────────────────

def find_fish_online(common_name, retries=3):
    """Look up any fish by common name directly from iNaturalist, with retries."""
    for attempt in range(retries):
        try:
            r = requests.get("https://api.inaturalist.org/v1/taxa/autocomplete", params={
                "q": common_name,
                "rank": "species",
                "locale": "en"
            }, timeout=10)

            query = common_name.strip().casefold()
            for result in r.json().get("results", []):
                candidates = [result.get("matched_term"), result.get("preferred_common_name")]
                if any(c and c.casefold() == query for c in candidates):
                    return {
                        "common": result.get("preferred_common_name", common_name),
                        "scientific": result.get("name"),
                        "id": result["id"]
                    }
            return None  # found results but no exact match

        except requests.exceptions.ConnectionError:
            if attempt < retries - 1:
                print(f"  ⚠️  Connection hiccup, retrying... ({attempt + 1}/{retries})")
                time.sleep(2)
            else:
                print("  ❌  Couldn't reach iNaturalist. Check your connection and try again.")
                return None

# ── Game ───────────────────────────────────────────────────────────────────────

def play(fish_list):
    mystery = random.choice(fish_list)
    max_guesses = 6
    guesses_used = 0

    print("\n🐟 FISHTAXY 🐟")
    print("Guess the mystery fish! You have 6 tries.")
    print("Clues show how close your guess is taxonomically.\n")

    while guesses_used < max_guesses:
        guess_input = input(f"Guess {guesses_used + 1}/{max_guesses} — enter a fish name: ").strip()

        if not guess_input:
            continue

        guess_fish = find_fish_online(guess_input)
        if not guess_fish:
            print("  ⚠️  Fish not found on iNaturalist — check spelling and try again.\n")
            continue  # doesn't cost a guess

        guesses_used += 1
        compare_taxonomy(guess_fish["id"], mystery["id"])

        if guess_fish["id"] == mystery["id"]:
            print(f"\n🎉 Correct! The fish was {mystery['common']} ({mystery['scientific']})")
            print(f"   Solved in {guesses_used}/{max_guesses} guesses!")
            return

    print(f"\n💀 Out of guesses! The fish was: {mystery['common']} ({mystery['scientific']})")

# ── Main loop ──────────────────────────────────────────────────────────────────

while True:
    print("\nBuilding fish list...", end=" ", flush=True)
    fish_list = build_fish_list()
    print(f"done ({len(fish_list)} fish loaded)")

    play(fish_list)

    again = input("\nPlay again? (y/n): ").strip().casefold()
    if again != "y":
        print("Thanks for playing! 🐟")
        break
