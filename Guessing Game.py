import random

easy_words = ["apple", "train", "tiger"]
medium_words = ["python", "bottle", "monkey", "planet", "laptop"]
hard_words = ["elephant", "diamond", "umbrella", "computer", "mountain"]

print("===== PASSWORD GUESSING GAME =====")
print("Choose Difficulty")
print("1. Easy")
print("2. Medium")
print("3. Hard")

level = input("\nEnter difficulty: ").lower()

if level == "easy":
    secret = random.choice(easy_words)

elif level == "medium":
    secret = random.choice(medium_words)

elif level == "hard":
    secret = random.choice(hard_words)

else:
    print("Invalid choice. Defaulting to Easy.")
    secret = random.choice(easy_words)

print(f"\nThe secret word has {len(secret)} letters.")

attempts = 0
max_attempts = 7

while attempts < max_attempts:

    guess = input("\nEnter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f"\n🎉 Congratulations! You guessed the word in {attempts} attempts.")
        break

    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += secret[i]
        else:
            hint += "_"

    print("Hint:", hint)
    print(f"Attempts Left: {max_attempts-attempts}")

else:
    print("\n❌ Game Over!")
    print("The secret word was:", secret)