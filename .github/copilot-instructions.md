# Query Language

## Working directory

Run all commands in the `viikko6/query-language` project directory:

```bash
cd viikko6/query-language
```

This is a Python 3.14 project managed with `uv`. It is dependency-free apart from the standard library.

## Build, run, and validation

Run the application:

```bash
uv run python src/index.py
```

The entry point fetches the NHL player data over HTTP, so a network connection is required for a successful run.

Compile all source modules without executing the application:

```bash
uv run python -m compileall -q src
```

Tests use the standard-library `unittest` framework and live in `tests/`. Run the full suite with:

```bash
PYTHONPATH=src uv run python -m unittest discover -s tests -v
```

Run one test with:

```bash
PYTHONPATH=src uv run python -m unittest tests.test_query_parser.QueryParserTests.test_parses_team_condition -v
```

## Architecture

- `src/index.py` assembles the application: `PlayerReader` loads remote player data, `Statistics` provides queries over the loaded players, and `parse()` converts the example query into a matcher for `Statistics.matches()`.
- `src/player_reader.py` downloads a semicolon-delimited text file and converts its fields into `Player` objects. It belongs at the I/O boundary; parsing and player construction are separate from statistics logic.
- `src/player.py` defines the player model. `points` is calculated as `goals + assists`; `__str__` defines the CLI display format.
- `src/statistics.py` owns in-memory collection operations: name search, team filtering, top-scorer sorting, and matcher-based filtering.
- `src/matchers.py` contains the matcher objects. Every matcher implements `test(player)`, while `And`, `Or`, and `Not` compose other matchers.
- `src/query_builder.py` provides the fluent API. It wraps one current matcher and uses immutable-style builder returns: each method returns a new `QueryBuilder` rather than mutating the existing builder. `negate()` wraps the current matcher with the existing `Not` matcher; `build()` returns the final matcher.
- `src/query_parser.py` implements the public `parse(query)` function for the textual query language. It parses atomic team and numeric predicates and composes them through `QueryBuilder`; `not` applies to one atom, then `and`, then `or` precedence is handled without parentheses.

## Project conventions

- Keep source modules in `src/`; imports in this project are module imports such as `from matchers import All`, rather than package-relative imports.
- The matcher protocol is intentionally duck typed: any object accepted by `Statistics.matches()` must expose a `test(player)` method.
- Attribute thresholds use dynamic `getattr(player, attr)` access in `HasAtLeast`, so query attribute names are passed as strings (for example, `"assists"` or `"points"`).
- `And` is the default composition for successive `QueryBuilder` calls. Use `one_of(...)` for alternatives; pass either raw matcher objects or `QueryBuilder` instances to `one_of()`.
- `All()` is the neutral matcher returned by a fresh `QueryBuilder`; a builder without further conditions therefore matches every player.
- Preserve the semicolon-separated remote player format and the existing field positions in `PlayerReader`.
