import json
import matplotlib.pyplot as plt
import re

# Load Whisper JSON
with open("theWorldBackwards.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Define plosive consonants (including 'ch' which is an affricate but often grouped with plosives)
plosives = ["p", "b", "t", "d", "k", "g", "c", "q", "ch"]
events = []

# Extract words with timestamps
for seg in data["segments"]:
    if "words" not in seg:
        continue
    for w in seg["words"]:
        # Clean the word (remove punctuation and convert to lowercase)
        word = re.sub(r'[^\w\s]', '', w["word"].lower().strip())
        
        # Check if word contains any plosive consonants
        contains_plosive = False
        for plosive in plosives:
            if plosive in word:
                contains_plosive = True
                break
        
        if contains_plosive and word:  # Make sure word is not empty after cleaning
            midpoint = (w["start"] + w["end"]) / 2  # use midpoint of start/end
            events.append({
                "word": word,
                "time": midpoint,
                "original": w["word"]  # Keep original for reference
            })

print(f"Found {len(events)} words with plosive consonants")

if events:  # Only plot if we found events
    # Prepare timeline
    times = [e["time"] for e in events]
    words = [e["word"] for e in events]
    
    plt.figure(figsize=(40, 6))
    plt.scatter(times, [1]*len(times), color="red", marker="|", s=30, alpha=0.8)
    
    # Add 3/4 tempo grid lines at 188 BPM
    bpm = 188
    beats_per_measure = 3
    seconds_per_beat = 60 / bpm
    seconds_per_measure = seconds_per_beat * beats_per_measure
    
    # Find the time range
    max_time = max(times) if times else 180  # fallback to 3 minutes
    
    # Draw measure lines (stronger)
    measure_times = []
    t = 0
    while t <= max_time:
        measure_times.append(t)
        t += seconds_per_measure
    
    for mt in measure_times:
        plt.axvline(x=mt, color='lightblue', linestyle='-', alpha=0.4, linewidth=1.5)
    
    # Draw beat lines (lighter)
    beat_times = []
    t = seconds_per_beat  # Start at first beat (not on measure line)
    while t <= max_time:
        if t not in measure_times:  # Don't double-draw measure lines
            beat_times.append(t)
        t += seconds_per_beat
    
    for bt in beat_times:
        plt.axvline(x=bt, color='lightblue', linestyle='-', alpha=0.2, linewidth=0.8)
    
    # Add word labels
    for i, (t, w) in enumerate(zip(times, words)):
        plt.text(t, 1.1 + (i % 3) * 0.1, w, rotation=45, ha="left", fontsize=8, alpha=0.8)
    
    plt.ylim(0.5, 2)
    plt.yticks([])
    plt.xlabel("Time (seconds)")
    plt.title("Words Containing Plosive Consonants Timeline (3/4 time at 188 BPM)")
    plt.grid(True, axis="x", linestyle="--", alpha=0.6)
    plt.tight_layout()
    
    # Print the events for debugging
    print("\nEvents found:")
    for e in events:
        print(f"  {e['time']:.2f}s: '{e['word']}' (original: '{e['original']}')")
    
    plt.show()
else:
    print("No words with plosive consonants found!")
