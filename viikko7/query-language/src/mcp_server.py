from pathlib import Path

from mcp.server import MCPServer

from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics


URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
LOG_FILE = Path(__file__).parent.parent / "mcp.log"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


def log(message: str) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        print(message, file=file)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the league-wide NHL 2024-25 top scorers, not a team-filtered list.

    Use this for questions about the overall scoring leaderboard. For a
    team-specific roster or statistic filter, use team_players or query_players.
    """
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return every player on one NHL team, without filtering by statistics.

    Provide the three-letter team abbreviation, such as EDM or NYR. If the
    request includes a goals, assists, or points condition, use query_players.
    """
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team.upper())]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Filter NHL players using the query language and return matching players.

    Atoms are `team = EDM`, `goals >= 10`, `assists < 20`, or `points >= 50`.
    Prefix one atom with `not`; combine atoms with `and` or `or`. `not` applies
    to one atom, then `and` has precedence over `or`. Parentheses are not
    supported. For example, use `team = EDM` to get Edmonton players, then
    compare their returned points to answer who scored the most on that team.
    """
    log(f"query_players(query={query!r})")
    return [str(player) for player in stats.matches(parse(query))]


if __name__ == "__main__":
    mcp.run()
