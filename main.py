from agents.scraper_agent import fetch_player_blurbs, save_blurbs_to_csv
from agents.summarizer_agent import generate_summary

if __name__ == "__main__":
    player_name = input("Enter a player name: ").strip()

    print("🔎 Fetching blurbs...")
    blurbs = fetch_player_blurbs(player_name)
    if not blurbs:
        print("❌ No blurbs found.")
        exit()

    save_blurbs_to_csv(blurbs)
    print(f"✅ Saved {len(blurbs)} blurbs.")

    # List of models to benchmark (label, model_name_in_ollama)
    models = [
        ("Mistral", "mistral"),
        ("Llama3.1", "llama3.1"),
    ]

    print("\n🧠 Generating summaries using multiple local models...\n")

    for label, model_name in models:
        print(f"=== {label} ===")
        summary = generate_summary(player_name, blurbs, model=model_name)
        print(summary)
        print("\n" + "-"*40 + "\n")
