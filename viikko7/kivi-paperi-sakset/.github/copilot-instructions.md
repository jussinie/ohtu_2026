# Project Instructions: Kivi-Paperi-Sakset

## Overview
This is a Rock-Paper-Scissors (Kivi-Paperi-Sakset) Python application (Python 3.14) with three game modes:
- `(a)` Player vs. Player (`KPSPelaajaVsPelaaja`)
- `(b)` Player vs. Simple AI (`KPSTekoaly` with `Tekoaly`)
- `(c)` Player vs. Improved AI (`KPSParempiTekoaly` with `TekoalyParannettu`)

## Toolchain & Commands (`uv`)
- This is a **`uv` project** — always use `uv` for dependency management and running commands (do not use raw `pip` or system `python` directly).
- Add runtime dependencies: `uv add <package>`
- Add dev/test dependencies: `uv add --dev <package>`
- Run the CLI app: `uv run python src/index.py`
- Run the web app: `uv run python src/app.py` (serves at `http://127.0.0.1:5001`, configurable via `PORT` env var)
- Run Robot Framework tests: `uv run robot tests` (automatically starts the web app on port `5002` and runs headless Chromium browser tests; on a fresh environment run `uv run rfbrowser init chromium` once first)

## Platform & Server Rules
- This project is developed on **macOS**.
- **Never use port `5000`** for the web application, as port 5000 is reserved on macOS (AirPlay Receiver). Use another port such as `5001` or `8000`.

## Reuse Existing Code
- **Reuse the existing codebase as much as possible and do not reimplement game logic.**
- Existing modules in `src/`:
  - `tuomari.py` (`Tuomari`): Tracks scores (`ekan_pisteet`, `tokan_pisteet`, `tasapelit`) and determines round outcomes (`kirjaa_siirto`).
  - `tekoaly.py` (`Tekoaly`) and `tekoaly_parannettu.py` (`TekoalyParannettu`): AI move strategies implementing `anna_siirto()` and `aseta_siirto(siirto)`.
  - `kivi_paperi_sakset.py` (`KiviPaperiSakset`): Base class with template method `pelaa()` and move validation `_onko_ok_siirto()`.
  - `kps_pelaaja_vs_pelaaja.py`, `kps_tekoaly.py`, `kps_parempi_tekoaly.py`: Concrete game modes.
  - `pelitehdas.py` (`Pelitehdas.luo_peli`): Factory for creating game instances.
  - `index.py`: CLI entry point.
  - `app.py`, `templates/`, `static/style.css`: Flask web UI reusing `Pelitehdas` and `KiviPaperiSakset.pelaa_kierros()`.
- Keep the existing CLI working, or refactor shared game logic cleanly so both CLI and web UI reuse the same core classes (`Tuomari`, `Tekoaly`, `TekoalyParannettu`, etc.) without duplicating rules or scoring.

## Coding & Design Conventions
- Follow clean object-oriented design principles:
  - Avoid copy-paste duplication (DRY).
  - Keep responsibilities well-separated (high cohesion, low coupling; avoid unnecessary dependencies on concrete classes).
  - Keep code simple, readable, and PEP 8 compliant; follow the existing Finnish domain naming conventions where appropriate.
- Follow basic security practices:
  - Validate user inputs (e.g., moves must be `"k"`, `"p"`, or `"s"`).
  - Do not hardcode secrets (e.g., Flask `secret_key` should come from an environment variable with a safe dev fallback or generated value) and do not leave `debug=True` enabled by default.
