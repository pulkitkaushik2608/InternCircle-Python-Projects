import random
import re

def guessing_game():
    secret = random.randint(1, 100)
    tries = 0
    while True:
        try:
            guess = int(input("Guess a number (1-100): "))
            if not 1 <= guess <= 100:
                print("Choose between 1 and 100."); continue
            tries += 1
            if guess < secret: print("Too low!")
            elif guess > secret: print("Too high!")
            else:
                print(f"Correct in {tries} attempts!"); break
        except ValueError: print("Enter a whole number.")

def word_counter():
    text = input("Enter a sentence or paragraph: ")
    words = re.findall(r"\b[\w']+\b", text)
    print("Words:", len(words))
    print("Unique words:", len(set(w.lower() for w in words)))
    print("Characters:", len(text))

while True:
    print("\n1 Guessing game  2 Word counter  3 Exit")
    choice = input("Choose: ").strip()
    if choice == "1": guessing_game()
    elif choice == "2": word_counter()
    elif choice == "3": break
    else: print("Invalid choice.")
