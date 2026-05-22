print("🎵 AI Mood Music Suggestion System")

mood = input("Enter your mood: ")

if mood.lower() == "happy":
    print("Suggested Songs:")
    print("1. Shape of You")
    print("2. Believer")
    print("3. Perfect")

elif mood.lower() == "sad":
    print("Suggested Songs:")
    print("1. Let Her Go")
    print("2. Someone Like You")
    print("3. Faded")

elif mood.lower() == "relaxed":
    print("Suggested Songs:")
    print("1. Perfect")
    print("2. Memories")
    print("3. Calm Down")

elif mood.lower() == "angry":
    print("Suggested Songs:")
    print("1. Legends Never Die")
    print("2. Enemy")
    print("3. Warriors")

else:
    print("Sorry! Mood not found.")