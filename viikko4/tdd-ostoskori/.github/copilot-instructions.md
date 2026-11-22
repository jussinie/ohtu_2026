# Repository instructions

## Build and test commands

- This is a Python 3.14 project managed with `uv`; the selected interpreter is recorded in `.python-version`.
- Set up dependencies: `uv sync`
- Execute tests with `uv run pytest`.
- Run the full test suite: `uv run pytest -q`
- Run one test file: `uv run pytest -q src/tests/ostoskori_test.py`
- Run one test method: `uv run pytest -q src/tests/ostoskori_test.py::TestOstoskori::test_ostoskorin_hinta_ja_tavaroiden_maara_alussa`
- Run tests by name: `uv run pytest -q -k "test_name_fragment"`
- There is no configured lint, type-check, or build command.

## Architecture

The implementation is a small TDD exercise for an in-memory shopping cart:

- `src/tuote.py` contains `Tuote`, a product with name and unit price.
- `src/ostos.py` contains `Ostos`, one cart line that combines a `Tuote` with a quantity and computes the line price.
- `src/ostoskori.py` contains `Ostoskori`, the cart API. Its public methods are currently mostly unimplemented and are the intended implementation target.
- `src/index.py` is an entry placeholder and has no application startup logic.
- `src/tests/` contains pytest-discoverable tests written with `unittest.TestCase`.

Use `Ostos` for quantity-aware per-product cart lines; `Ostoskori` coordinates collection and total operations. `Ostoskori.lisaa_tuote` and `poista_tuote` accept `Tuote` objects rather than raw names or prices.

## Code conventions

- Keep application modules under `src/` and tests under `src/tests/`.
- Import sibling modules using their bare module names, for example `from tuote import Tuote`, because pytest is configured as a source-layout test run by this repository.
- Preserve the existing Finnish API and method names (`Ostoskori`, `lisaa_tuote`, `poista_tuote`, `tavaroita_korissa`, `hinta`, `ostokset`, `tyhjenna`).
- Tests use `unittest.TestCase` and `setUp`; keep new test names in the existing Finnish, behavior-oriented style.
- `Ostos.muuta_lukumaaraa` clamps quantities at zero, so callers should not expect negative quantities.
- Do not change `src/ostos.py` or `src/tuote.py`.
- Do not edit tests unless the user explicitly asks.
- Always implement the absolute minimal code needed to make the tests pass.
