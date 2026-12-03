# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

VibeMatch 1.0

---

## 2. Intended Use  

VibeMatch 1.0 is a content-based music recommendation simulation built for classroom exploration and learning how preference-scoring models behave.

It generates ranked song suggestions from a small catalog along with plain-language reasons explaining why each track earned its points.

It assumes a user can describe what they want in the moment through a single preferred genre, a preferred mood, a target energy level, whether they like acoustic music, and how much each of those factors matters.

It is designed strictly for educational experimentation and demonstration rather than production use with real streaming users.

---

## 3. How the Model Works  

Imagine you have a list of songs and a card showing what kind of vibe someone wants right now. VibeMatch 1.0 compares each song's traits to what the listener asked for and adds up points to see which tracks fit best.

Song features used: Each track has a genre and mood label along with audio measurements such as energy and acousticness (while the catalog also includes tempo, valence, and danceability).

User preferences considered: The model looks at the listener's favorite genre, favorite mood, desired energy level, whether they prefer acoustic or nonacoustic sounds, and custom importance weights for each category.

Turning preferences into a score: A song gets points if its genre or mood matches what the user picked, extra points the closer its energy is to the user's target energy, and points added or subtracted depending on whether its acousticness matches the user's acoustic preference.

Changes from the starter logic: The implementation adds configurable feature weights so different traits can be emphasized or dialed back, deterministic tie breaking so rankings stay consistent, clear score explanations, and full compatibility across both the class/function interfaces and the command line runner.

---

## 4. Data  

The model uses the provided data/songs.csv file as its song catalog.

Catalog size: There are 10 songs in the catalog.

Genres and moods represented: The catalog spans multiple genres (such as pop, indie pop, lofi, and related styles) and moods (such as happy, chill, focused, and intense).

Data modifications: No songs were added to or removed from data/songs.csv during this simulation.

Missing parts of musical taste: The dataset is tiny and does not include lyrics, vocals, release era, artist popularity, cultural context, or how a listener's mood changes across different times of day or real listening history.

---

## 5. Strengths  

VibeMatch 1.0 works best when a listener has a clear mood or energy target and wants transparent, easy to follow suggestions.

It gives sensible results for straightforward profiles such as upbeat pop/happy listening or calm, low energy lofi sessions.

It captures the intuition that matching overall energy and acoustic feel can keep a playlist cohesive even when exact tags differ slightly.

Recommendations match intuition well when tracks align across multiple traits at once, such as Sunrise City in the pop/happy run or Library Rain and Midnight Coding in the chill lofi run.  

---

## 6. Limitations and Bias 

Because the catalog is small and the scoring rules are simple, the system has several blind spots and fairness risks.

Features not considered: It ignores lyrics, language, tempo, danceability, valence, past skips or replays, and situational context like working out versus studying.

Underrepresented genres or moods: Narrower or less common genres and moods have very few candidates in a 10 track list, leading to fewer relevant options.

Overfitting to one preference: Giving a large weight to a single trait like exact genre or energy closeness can push other important mismatches into the top spots.

Unintentional favoritism: Exact-word matching and high weights on familiar labels can favor tracks that match standard tags or well represented profiles while overlooking adjacent styles or less prominent artists.  

---

## 7. Evaluation  

The model was checked using automated unit tests (pytest) and side-by-side runs from src/main.py using data/songs.csv.

Profiles tested: We tested a default upbeat pop/happy profile (energy=0.80, likes_acoustic=False) and a chill lofi profile (energy=0.35, likes_acoustic=True) with higher weights on energy (2.5) and acousticness (1.5) and lower weights on genre and mood (1.0).

What we looked for: We checked that songs matching the requested traits scored higher, that ties broke consistently, that explanations matched the point math, and that changing weights shifted rankings logically.

What surprised us: Raising the energy and acoustic weights still allowed Focus Flow (lofi, focused) to score 4.88 even without an exact chill mood match because its low energy (0.40) and high acousticness (0.78) carried strong weight.

Comparisons run: Comparing the default weights against the re-weighted lofi run showed how adjusting weights shifts rankings from strict label matching toward sonic similarity.

---

## 8. Future Work  

Several upgrades would make the simulation more realistic and helpful in future iterations.

Additional features and preferences: Incorporate tempo_bpm, valence, and danceability into scoring, along with multi genre preferences or mood ranges.

Better explanations: Summarize why a runner up missed the top spot or highlight trade offs when a song matches energy well but misses mood.

Improving diversity: Add diversity or novelty adjustments so top recommendations do not repeat near identical tracks or a single artist.

Handling complex tastes: Blend content based matching with listening history and time of day context so recommendations adapt to changing listener moods.

---

## 9. Personal Reflection  

Building this project showed how a recommender turns raw numbers and labels into ranked lists through explicit rules and weights rather than magic. One interesting discovery was how much a small change in feature weights can reshape the top three songs, even on a 10 track list. It changed how I look at real music recommendation apps because now I notice how much their "for you" feeds depend on which signals the platform chooses to weigh most heavily and what gets left out of the data.
