import csv
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool
    weights: Optional[Dict[str, float]] = None


def _default_weights() -> Dict[str, float]:
    return {
        "genre": 2.0,
        "mood": 1.5,
        "energy": 1.0,
        "acoustic": 0.5,
    }


def _score_attributes(
    favorite_genre: Optional[str],
    favorite_mood: Optional[str],
    target_energy: Optional[float],
    likes_acoustic: Optional[bool],
    song_genre: str,
    song_mood: str,
    song_energy: float,
    song_acousticness: float,
    weights: Optional[Dict[str, float]] = None,
) -> Tuple[float, List[str]]:
    w = _default_weights()
    if weights:
        w.update(weights)

    score = 0.0
    reasons: List[str] = []

    if favorite_genre and song_genre.strip().lower() == favorite_genre.strip().lower():
        pts = w["genre"]
        score += pts
        reasons.append(f"matches favorite genre '{song_genre}' (+{pts:.2f})")

    if favorite_mood and song_mood.strip().lower() == favorite_mood.strip().lower():
        pts = w["mood"]
        score += pts
        reasons.append(f"matches favorite mood '{song_mood}' (+{pts:.2f})")

    if target_energy is not None:
        closeness = max(0.0, 1.0 - abs(float(song_energy) - float(target_energy)))
        pts = closeness * w["energy"]
        score += pts
        reasons.append(
            f"energy {float(song_energy):.2f} is close to target {float(target_energy):.2f} (+{pts:.2f})"
        )

    if likes_acoustic is not None:
        is_acoustic = float(song_acousticness) >= 0.5
        if likes_acoustic and is_acoustic:
            pts = w["acoustic"]
            score += pts
            reasons.append(f"acousticness {float(song_acousticness):.2f} fits preference for acoustic (+{pts:.2f})")
        elif not likes_acoustic and not is_acoustic:
            pts = w["acoustic"]
            score += pts
            reasons.append(f"acousticness {float(song_acousticness):.2f} fits preference for non-acoustic (+{pts:.2f})")
        else:
            penalty = 0.5 * w["acoustic"]
            score -= penalty
            reasons.append(f"acousticness {float(song_acousticness):.2f} differs from preference (-{penalty:.2f})")

    if not reasons:
        reasons.append("baseline catalog match")

    return round(score, 4), reasons


class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def _score_song_obj(self, user: UserProfile, song: Song) -> Tuple[float, List[str]]:
        return _score_attributes(
            favorite_genre=user.favorite_genre,
            favorite_mood=user.favorite_mood,
            target_energy=user.target_energy,
            likes_acoustic=user.likes_acoustic,
            song_genre=song.genre,
            song_mood=song.mood,
            song_energy=song.energy,
            song_acousticness=song.acousticness,
            weights=user.weights,
        )

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        if k <= 0:
            return []
        ranked = sorted(
            self.songs,
            key=lambda s: (-self._score_song_obj(user, s)[0], s.id),
        )
        return ranked[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        score, reasons = self._score_song_obj(user, song)
        return f"'{song.title}' by {song.artist} scored {score:.2f} because it " + "; ".join(reasons) + "."


def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    songs: List[Dict] = []
    with open(csv_path, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not row.get("id"):
                continue
            songs.append({
                "id": int(row["id"]),
                "title": row["title"].strip(),
                "artist": row["artist"].strip(),
                "genre": row["genre"].strip(),
                "mood": row["mood"].strip(),
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            })
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    favorite_genre = user_prefs.get("favorite_genre") or user_prefs.get("genre")
    favorite_mood = user_prefs.get("favorite_mood") or user_prefs.get("mood")
    target_energy = user_prefs.get("target_energy")
    if target_energy is None:
        target_energy = user_prefs.get("energy")

    likes_acoustic = user_prefs.get("likes_acoustic")
    weights = user_prefs.get("weights")

    return _score_attributes(
        favorite_genre=favorite_genre,
        favorite_mood=favorite_mood,
        target_energy=target_energy,
        likes_acoustic=likes_acoustic,
        song_genre=str(song.get("genre", "")),
        song_mood=str(song.get("mood", "")),
        song_energy=float(song.get("energy", 0.0)),
        song_acousticness=float(song.get("acousticness", 0.0)),
        weights=weights,
    )


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    if k <= 0:
        return []

    scored_items: List[Tuple[Dict, float, str]] = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = f"'{song.get('title', 'Unknown')}' by {song.get('artist', 'Unknown')} - " + "; ".join(reasons)
        scored_items.append((song, score, explanation))

    scored_items.sort(key=lambda item: (-item[1], item[0].get("id", 0)))
    return scored_items[:k]