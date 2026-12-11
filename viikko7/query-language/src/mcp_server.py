from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse
from pathlib import Path

LOG_FILE = Path(__file__).parent.parent / "mcp.log"
URL = f"https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")

def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    '''Return the players with the most points in the NHL 2024-25 season.'''
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team_name: str) -> list[str]:
    '''Return the players of the given team.'''
    log(f"team_players(team={team_name!r})")
    return [str(player) for player in stats.team(team_name)]

@mcp.tool()
def query_players(query: str) -> list[str]:
    '''Return the players that match the given query.'''
    log(f"query_players(query={query!r})")
    return [str(player) for player in stats.matches(parse(query))]


if __name__ == "__main__":
    mcp.run()
