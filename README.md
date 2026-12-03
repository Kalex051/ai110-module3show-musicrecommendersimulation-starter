# 🎵 Music Recommender Simulation

## Project Summary

This project implements a content-based music recommender simulation in Python (src/recommender.py and src/main.py) using a 10-track catalog in data/songs.csv. It models songs and user taste preferences (genre, mood, energy, and likes_acoustic, with customizable feature weights), computes a transparent weighted score for each track, ranks the top recommendations, and explains the point breakdown behind each match. By testing different profiles and weight configurations and documenting catalog limitations and filter-bubble risks, it mirrors how real-world recommendation systems balance explicit preferences, feature weighting, and trade-offs between relevance and discovery.

---

## How The System Works

Each Song stores identifying details (id, title, artist), category labels (genre, mood), and audio attributes (energy, tempo_bpm, valence, danceability, acousticness), while the current scoring rule uses genre, mood, energy, and acousticness directly. A UserProfile stores the listener's preferred genre, mood, target_energy, and likes_acoustic setting along with optional feature weights (genre, mood, energy, and acoustic) that adjust how much each trait matters. To score a song, the recommender compares its attributes to the user profile—adding weighted points for matching genre and mood, adding points proportional to how close energy is to target_energy, and adding or subtracting weighted points based on whether acousticness (at least 0.5) matches likes_acoustic. Finally, the recommender ranks all candidate songs from highest to lowest total score (breaking ties by id), returns the top k tracks, and generates an explanation showing how each feature contributed to the score.

You can include a simple diagram or bullet list if helpful.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```
# Experiment 1
# User profile: genre=pop, mood=happy, energy=0.80, likes_acoustic=False
# Recommendations:
#   1. Sunrise City (pop, happy) - Score: 4.98
#   2. Gym Hero (pop, intense) - Score: 3.37
#   3. Rooftop Lights (indie pop, happy) - Score: 2.96

# Experiment 2
# User profile: genre=lofi, mood=chill, energy=0.35, likes_acoustic=True (weights: genre=1.0, mood=1.0, energy=2.5, acoustic=1.5)
# Recommendations:
#   1. Library Rain (lofi, chill) - Score: 6.00
#   2. Midnight Coding (lofi, chill) - Score: 5.82
#   3. Focus Flow (lofi, focused) - Score: 4.88
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

I ran two experiments in src/main.py against the 10-track catalog in data/songs.csv to evaluate how changing user taste profiles and adjusting feature weights shift song rankings:

Experiment 1 — Default Weights on an Upbeat Pop Profile: Using the baseline weights (genre: 2.0, mood: 1.5, energy: 1.0, acoustic: 0.5) with a profile preferring pop, happy, 0.80 energy, and nonacoustic tracks, categorical label matches dominated the ranking. Sunrise City placed first (4.98) by matching all four attributes, while Gym Hero (3.37, pop + intense) outscored Rooftop Lights (2.96, indie pop + happy) because an exact genre match (+2.0) outweighs an exact mood match (+1.5).

Experiment 2 — Shifting Weight Toward Audio Features on a Chill Lofi Profile: Switching to a lofi / chill profile (target_energy: 0.35, likes_acoustic: True) and lowering categorical weights (genre: 1.0, mood: 1.0) while increasing continuous audio weights (energy: 2.5, acoustic: 1.5) rewarded acoustic and low energy alignment much more heavily. Library Rain (6.00) and Midnight Coding (5.82) took the top spots by matching every criterion, while Focus Flow (lofi, focused) still scored 4.88 without a mood match thanks to its 0.40 energy (+2.38) and 0.78 acousticness (+1.50).



---

## Limitations and Risks

Tiny catalog coverage: The system only evaluates the 10 tracks in data/songs.csv, so users with niche or less-represented preferences often receive partial matches rather than true discoveries.

No understanding of lyrics, vocals, or cultural context: Recommendations rely purely on numeric audio metrics and short text tags the model cannot read lyrics, recognize language, or understand deeper emotional nuance.

Rigid exact string tag matching: Genre and mood comparisons require an exact match, meaning closely related styles (such as "pop" vs. "indie pop") receive zero genre credit.

Unused audio attributes and missing user behavior: Features already in the dataset (tempo_bpm, valence, danceability) are not scored yet, and the recommender does not adapt over time from listening history, skips, or repeat plays.

Filter bubble and over favoring bias: Assigning heavy weights to exact genre and mood matches can repeatedly surface the same narrow style of songs while crowding out adjacent tracks and underrepresented artists.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Working on this recommender made it clear how data turns into predictions: you take specific song traits and listener preferences, convert them into points using a set of weights, and rank the tracks from highest score to lowest. Adjusting those weights completely changes what gets recommended—putting more weight on exact tags like genre and mood locks in strict label matches, while giving more weight to audio traits like energy and acousticness brings forward songs that match the overall vibe even if the mood label is slightly different. Adding plain language explanations for each score also helps show exactly why one song beat another instead of leaving the ranking as a mystery.

At the same time, it is easy to see how bias and unfairness can creep into systems like this through both the catalog and the scoring rules. If the song list mostly features a handful of mainstream genres or moods, anyone with different tastes gets stuck with weak partial matches. Even with a better catalog, exact-word matching and heavy weights on familiar preferences can trap listeners in a filter bubble constantly repeating the same narrow style of tracks while overlooking closely related subgenres or less represented artists.



