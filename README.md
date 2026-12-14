# Netflix Data Analyzer (CLI)

A simple Python project analyzing a sample of Netflix catalog data using basic control flow (loops, conditionals, and sequence manipulation) without any third-party libraries.

I built this project to practice writing clean, bug-free Python logic and handling dirty, missing data.

## What this script does
- **Calculates Average Ratings:** Computes the average IMDb score while properly ignoring missing (`None`) values.
- **Filters Movies:** Finds movies longer than 100 minutes with high IMDb ratings ($\ge 7.0$).
- **Direct Search:** Matches movies by genre and country, with safe fallbacks for missing director names.
- **View-Count Categorization:** Groups entries into categories (`Blockbuster`, `Moderate Hit`, etc.) based on total views.
- **Interactive CLI:** A simple terminal loop to search movies by country or see a quick count of Movies vs. TV Shows.

## Setup & Usage

No dependencies needed. Just clone and run:
```bash
python main.py
