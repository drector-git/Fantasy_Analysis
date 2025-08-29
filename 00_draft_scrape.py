import requests
import csv

def get_draft_picks(draft_id):
    url = f"https://api.sleeper.app/v1/draft/{draft_id}/picks"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch draft data: {response.status_code}")
    
    return response.json()

def get_player_map():
    url = "https://api.sleeper.app/v1/players/nfl"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Failed to fetch player data")

    return response.json()

def save_to_csv(draft_picks, player_map, filename="sleeper_draft_picks.csv"):
    with open(filename, mode="w", newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Header
        writer.writerow([
            "Pick #", "Round", "Draft Slot", "Player Name", 
            "Position", "Team", "Roster ID", "Picked By"
        ])

        # Rows
        for pick in draft_picks:
            player_id = pick.get("player_id")
            player_info = player_map.get(player_id, {})
            name = player_info.get("full_name", "Unknown")
            team = player_info.get("team", "Unknown")
            position = player_info.get("position", "Unknown")

            writer.writerow([
                pick.get("pick_no"),
                pick.get("round"),
                pick.get("draft_slot"),
                name,
                position,
                team,
                pick.get("roster_id"),
                pick.get("picked_by")
            ])

    print(f"Draft data saved to '{filename}'")

# --------------------------
# Main execution starts here
# --------------------------

if __name__ == "__main__":
    # Replace this with your actual draft ID
    draft_id = "99999999999999999" # Example draft ID  

    try:
        draft_picks = get_draft_picks(draft_id)
        player_map = get_player_map()
        save_to_csv(draft_picks, player_map)
    except Exception as e:
        print(f"Error: {e}")