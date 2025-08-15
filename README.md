# GDG Ghardaia Discord Bot (MVVM)

This is a Discord bot structured with MVVM (Model-View-ViewModel).

- View: Discord-facing layer (bot entrypoint, cogs, events)
- ViewModel: Presentation logic that orchestrates services/repositories
- Model: Domain entities
- Services/Repositories: Infra/persistence and supporting services

## Setup

1) Create and activate a virtualenv
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate

2) Install dependencies
   pip install -r requirements.txt

3) Configure environment
   cp .env.example .env
   # Put your Discord token in .env

4) Run
   python -m src.main

## Folder structure

- src/
  - main.py
  - config/
  - models/
  - repositories/
  - services/
  - viewmodels/
  - views/
    - cogs/
  - utils/
- tests/

## Notes

- MVVM boundaries:
  - View calls ViewModel methods and renders responses back to Discord.
  - ViewModel contains presentation/business logic and uses repositories/services.
  - Models are simple domain entities (dataclasses).
- You can extend repositories to use JSON/SQLite later without changing View or ViewModel signatures.

