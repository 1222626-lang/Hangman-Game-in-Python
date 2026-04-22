import random
import os


class HangmanGame:
    def __init__(self):
        self.max_attempts = 6
        self.score_file = "scores.txt"
        self.words = self.load_words("words.txt")

        self.hangman_stages = [
            """
               -----
               |   |
                   |
                   |
                   |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
                   |
                   |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
               |   |
                   |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
              /|   |
                   |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
                   |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
              /    |
                   |
            =========
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
              / \\  |
                   |
            =========
            """
        ]

    # 📂 Load words from external file
    def load_words(self, file_name):
        try:
            with open(file_name, "r") as f:
                words = f.read().splitlines()
                words = [w.lower() for w in words if w.isalpha()]
                return list(set(words))
        except FileNotFoundError:
            print("❌ Words file not found!")
            return ["python", "code", "game"]

    # 🎯 Select word based on difficulty
    def get_word(self, difficulty):
        if difficulty == "easy":
            filtered = [w for w in self.words if 3 <= len(w) <= 5]
        elif difficulty == "medium":
            filtered = [w for w in self.words if 6 <= len(w) <= 8]
        else:
            filtered = [w for w in self.words if len(w) >= 9]

        return random.choice(filtered) if filtered else random.choice(self.words)

    # 🧠 Choose difficulty level
    def choose_difficulty(self):
        while True:
            print("\nChoose difficulty:")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")

            choice = input("Enter your choice: ")

            if choice == "1":
                return "easy"
            elif choice == "2":
                return "medium"
            elif choice == "3":
                return "hard"
            else:
                print("❌ Invalid choice, try again!")

    # 💾 Save game result
    def save_score(self, result):
        with open(self.score_file, "a") as f:
            f.write(result + "\n")

    # 📊 Display score history
    def show_scores(self):
        if os.path.exists(self.score_file):
            print("\n📊 Score History:")
            with open(self.score_file, "r") as f:
                print(f.read())
        else:
            print("\nNo scores available yet.")

    # 🎮 Main game logic
    def play(self):
        difficulty = self.choose_difficulty()
        word = self.get_word(difficulty)

        guessed_letters = []
        attempts = self.max_attempts
        display_word = ["_"] * len(word)

        print("\n🎮 Welcome to Hangman Game!")

        while attempts > 0 and "_" in display_word:
            print(self.hangman_stages[self.max_attempts - attempts])
            print("Word:", " ".join(display_word))
            print("Attempts left:", attempts)

            guess = input("Enter a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print("❌ Please enter a single valid letter.")
                continue

            if guess in guessed_letters:
                print("⚠️ You already guessed this letter.")
                continue

            guessed_letters.append(guess)

            if guess in word:
                print("✅ Correct guess!")
                for i in range(len(word)):
                    if word[i] == guess:
                        display_word[i] = guess
            else:
                print("❌ Wrong guess!")
                attempts -= 1

        # Result
        if "_" not in display_word:
            print("\n🎉 You WON! The word was:", word)
            self.save_score("WIN")
        else:
            print(self.hangman_stages[-1])
            print("\n💀 You LOST! The word was:", word)
            self.save_score("LOSE")

        self.show_scores()

    # 🔁 Restart option
    def start(self):
        while True:
            self.play()
            again = input("\nPlay again? (y/n): ").lower()
            if again != "y":
                print("👋 Thanks for playing!")
                break


# 🚀 Run the game
if __name__ == "__main__":
    game = HangmanGame()
    game.start()