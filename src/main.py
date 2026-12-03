"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from pathlib import Path
from src.recommender import load_songs, recommend_songs


def main() -> None:
    csv_path = Path(__file__).resolve().parent.parent / "data" / "songs.csv"
    print("CSV path:", csv_path, "Exists:", csv_path.exists())
    songs = load_songs(str(csv_path))
    print("Loaded songs count:", len(songs))

    profiles = [
        (
            "Experiment 1 - Default Pop/Happy Profile",
            {"genre": "pop", "mood": "happy", "energy": 0.8, "likes_acoustic": False},
        ),
        (
            "Experiment 2 - Chill Lofi + Higher Energy/Acoustic Weights",
            {
                "genre": "lofi",
                "mood": "chill",
                "energy": 0.35,
                "likes_acoustic": True,
                "weights": {"genre": 1.0, "mood": 1.0, "energy": 2.5, "acoustic": 1.5},
            },
        ),
    ]

    for label, user_prefs in profiles:
        print(f"=== {label} ===")
        recommendations = recommend_songs(user_prefs, songs, k=3)
        for song, score, explanation in recommendations:
            print(f"{song['title']} ({song['genre']}, {song['mood']}) - Score: {score:.2f}")
            print(f"  Because: {explanation}")
        print()


if __name__ == "__main__":
    main()