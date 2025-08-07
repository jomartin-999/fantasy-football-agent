import requests
from bs4 import BeautifulSoup
import csv
import os

def fetch_player_blurbs(player_name, max_results=5):
    url = "https://www.fantasypros.com/nfl/news.php"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    player_name_lower = player_name.lower()
    blurbs = []

    for item in soup.select("div.player-news-item"):
        full_text = item.get_text().lower()
        if player_name_lower not in full_text:
            continue

        # Get the name from the image alt or link
        name_tag = item.select_one("div.player-news-image img")
        player_full_name = name_tag["alt"] if name_tag else "Unknown Player"

        # Get headline
        headline_tag = item.select_one("div.player-news-header a")
        headline = headline_tag.text.strip() if headline_tag else "No headline"

        # Get fantasy impact
        impact = ""
        for p in item.find_all("p"):
            if "fantasy impact" in p.get_text().lower():
                impact = p.get_text(strip=True)
                break

        # Get date (from inline <p> tag with date string)
        date_tag = item.select_one("div.player-news-header p")
        date = date_tag.get_text(strip=True).split("By")[0].strip() if date_tag else "Unknown date"

        blurbs.append({
            "player": player_full_name,
            "date": date,
            "headline": headline,
            "impact": impact
        })

        if len(blurbs) >= max_results:
            break

    return blurbs


def save_blurbs_to_csv(blurbs, output_path="data/player_blurbs.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["player", "date", "headline", "impact"])
        writer.writeheader()
        writer.writerows(blurbs)

# For testing:
if __name__ == "__main__":
    name = input("Enter a player name: ")
    blurbs = fetch_player_blurbs(name)
    if blurbs:
        save_blurbs_to_csv(blurbs)
        print(f"Saved {len(blurbs)} blurbs for {name}")
    else:
        print("No blurbs found.")
