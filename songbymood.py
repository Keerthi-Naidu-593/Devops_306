
import random

songs = {
    "happy": [
        "APT. - ROSÉ & Bruno Mars",
        "Golden - Harry Styles",
        "Levitating - Dua Lipa"
    ],
    "sad": [
        "Let Her Go - Passenger",
        "Someone You Loved - Lewis Capaldi",
        "The Night We Met - Lord Huron"
    ],
    "energetic": [
        "Believer - Imagine Dragons",
        "Unstoppable - Sia",
        "Centuries - Fall Out Boy"
    ],
    "calm": [
        "Snowman - Sia",
        "Until I Found You - Stephen Sanchez",
        "Perfect - Ed Sheeran"
    ]
}

print("=" * 35)
print("       MOODIFY 🎧")
print("   Your Mood, Your Music")
print("=" * 35)

print("\nChoose your mood:")
print("1. Happy")
print("2. Sad")
print("3. Energetic")
print("4. Calm")

choice = input("\nEnter your choice: ")

moods = {
    "1": "happy",
    "2": "sad",
    "3": "energetic",
    "4": "calm"
}

if choice in moods:
    mood = moods[choice]

    print("\nYour mood:", mood.upper())
    print("\nHere are your recommendations:\n")

    recommendations = random.sample(
        songs[mood], 2
    )

    for i, song in enumerate(recommendations, 1):
        print(f"{i}. {song}")

    print("\nEnjoy your music! 🎶")

else:
    print("Invalid choice. Try again!")
