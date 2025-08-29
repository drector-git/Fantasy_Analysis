import requests
import csv

LEAGUE_ID = "9999999999999999999"  # Replace this

# URLs
USERS_URL = f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/users"
ROSTERS_URL = f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/rosters"
PLAYERS_URL = "https://api.sleeper.app/v1/players/nfl"

def safe_get_json(url, name):
    try:
        res = requests.get(url)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        print(f"Failed to fetch {name}: {e}")
        return None

# Fetch data
users = safe_get_json(USERS_URL, "users")
rosters = safe_get_json(ROSTERS_URL, "rosters")
players_data = safe_get_json(PLAYERS_URL, "players")

# Exit if any fetch failed
if not users or not rosters or not players_data:
    print("Failed to fetch required data. Please check the league ID and try again.")
    exit()

# Map user_id → display_name
user_map = {user['user_id']: user.get('display_name', 'Unknown') for user in users}

# Build the data
team_data = []
for roster in rosters:
    user_id = roster.get('owner_id')
    owner_name = user_map.get(user_id, "Orphaned Team")
    roster_id = roster.get('roster_id')
    players = roster.get('players') or []

    for player_id in players:
        player_info = players_data.get(player_id, {})
        full_name = player_info.get("full_name", "Unknown")
        position = player_info.get("position", "N/A")
        team = player_info.get("team", "N/A")

        team_data.append({
            "roster_id": roster_id,
            "owner": owner_name,
            "player_id": player_id,
            "player_name": full_name,
            "position": position,
            "nfl_team": team
        })

# Save to CSV
csv_file = "sleeper_team_rosters_with_names.csv"
with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["roster_id", "owner", "player_id", "player_name", "position", "nfl_team"])
    writer.writeheader()
    writer.writerows(team_data)

print(f"Saved {len(team_data)} players to {csv_file}")
