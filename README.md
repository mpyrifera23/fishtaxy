# Fishtaxy
 
## Overview
A terminal-based fish taxonomy guessing game that integrates with the iNaturalist API. A mystery fish is chosen each round — guess it in 6 tries using taxonomy clues, Wordle-style.
 
## Language
- **Python** (100%)
## Features
 
### Fishtaxy (`fishtaxy.py`)
A command-line game that challenges players to identify a mystery fish through taxonomy comparison.
 
**Functionality:**
- Fetches a randomised pool of ~150 fish from iNaturalist each round (bony fish + sharks & rays)
- Picks a random mystery fish from the pool
- Accepts any real fish common name as a guess — not limited to the pool
- Compares guess to mystery fish rank by rank: Kingdom → Phylum → Class → Order → Family → Genus → Species
- Displays ✅ / ❌ for each rank to guide the next guess
- 6 guesses per round, with the answer revealed on loss
- Retry logic for connection drops from the iNaturalist API
- Replay support without restarting the script
- Auto-creates `fishlib/` directory and caches fish pool to `fishlib/fish_list.json`
**Example round:**
```
🐟 FISHTAXY 🐟
Guess the mystery fish! You have 6 tries.
 
Guess 1/6 — enter a fish name: great white shark
 
  RANK         YOUR GUESS                MATCH
  --------------------------------------------------
  kingdom      Animalia                  ✅
  phylum       Chordata                  ✅
  class        Chondrichthyes            ✅
  order        Lamniformes               ❌
  family       Lamnidae                  ❌
  genus        Carcharodon               ❌
  species      Carcharodon carcharias    ❌
 
Guess 2/6 — enter a fish name:
```
 
**Fish pool sources:**
- Actinopterygii (ray-finned / bony fish) — iNaturalist taxon `47178`
- Chondrichthyes (sharks & rays) — iNaturalist taxon `47273`
**Dependencies:**
- `requests` — For making HTTP requests to the iNaturalist API
## Getting Started
 
### Prerequisites
- Python 3.9+
- `requests` library
### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/mpyrifera23/fishtaxy.git
   cd fishtaxy
   ```
 
2. Install dependencies:
   ```bash
   pip3 install requests
   ```
 
## Usage
 
Run the game:
```bash
python3 fishtaxy.py
```
 
The game will build a fresh fish pool, pick a mystery fish, and start the round. Type any fish common name at the prompt to guess:
```
Building fish list... done (147 fish loaded)
 
🐟 FISHTAXY 🐟
Guess the mystery fish! You have 6 tries.
 
Guess 1/6 — enter a fish name:
```
 
After each round you'll be asked to play again:
```
Play again? (y/n):
```
 
## Project Structure
```
fishtaxy/
├── fishtaxy.py
└── fishlib/
    └── fish_list.json    # auto-generated each round
```
 
## Contributing
Contributions and improvements are welcome! Feel free to fork, make changes, and submit pull requests.
 
## Author
- **mpyrifera23** — [GitHub Profile](https://github.com/mpyrifera23)
## Notes
This is an experimental/learning project. Code and functionality may change frequently as concepts are explored and tested.