import random
import sys
from text_comparison import TextComparison

class WondersGame:
    def __init__(self):
        # Dictionary of ancient wonders with their clues
        self.wonders = {
            "Great Pyramid of Giza": [
                "I am the only ancient wonder that still stands today.",
                "I am located in Egypt and was built as a tomb for a pharaoh.",
                "I am made of limestone blocks and have a triangular shape."
            ],
            "Hanging Gardens of Babylon": [
                "I was said to be built by King Nebuchadnezzar II for his wife.",
                "I was located in what is now Iraq and featured terraced gardens.",
                "I was irrigated by a complex system of pumps and channels."
            ],
            "Temple of Artemis at Ephesus": [
                "I was a grand temple dedicated to the Greek goddess of hunting.",
                "I was located in what is now Turkey and was destroyed multiple times.",
                "I was rebuilt several times, with the final version being the most magnificent."
            ],
            "Statue of Zeus at Olympia": [
                "I was a massive statue of the king of the Greek gods.",
                "I was located in Greece and made of ivory and gold.",
                "I was created by the famous sculptor Phidias around 435 BC."
            ],
            "Mausoleum at Halicarnassus": [
                "I was a grand tomb built for King Mausolus and his wife.",
                "I was located in what is now Turkey and gave my name to all future mausoleums.",
                "I was designed by Greek architects and decorated with elaborate sculptures."
            ],
            "Colossus of Rhodes": [
                "I was a massive bronze statue that stood at the entrance to a harbor.",
                "I was located on the Greek island of Rhodes and represented the sun god Helios.",
                "I was about 33 meters tall and was destroyed by an earthquake in 226 BC."
            ],
            "Lighthouse of Alexandria": [
                "I was a tall tower that guided ships into the harbor of Alexandria.",
                "I was located in Egypt and stood on the island of Pharos.",
                "I was one of the tallest man-made structures of the ancient world."
            ]
        }
        
        self.score = 0
        self.total_wonders = len(self.wonders)
        self.played_wonders = set()
        self.menu_width = 50
        self.text_comparison = TextComparison()
    def display_menu(self):
        """Display the main menu and handle user choice."""
        while True:
            print("\n" + "="*self.menu_width)
            print("    EIGHT ANCIENT WONDERS OF THE WORLD")
            print("="*self.menu_width)
            print("1. Start a New Game")
            print("2. Quit")
            print("="*self.menu_width)
            
            choice = input("Enter your choice (1 or 2): ").strip()
            
            if choice == "1":
                self.start_new_game()
            elif choice == "2":
                print("\nThank you for playing! Goodbye!")
                sys.exit()
            else:
                print("Invalid choice. Please enter 1 or 2.")
    
    def start_new_game(self):
        """Start a new game session."""
        self.score = 0
        self.played_wonders = set()
        
        print("\n" + "="*self.menu_width)
        print("    NEW GAME STARTED!")
        print("="*self.menu_width)
        print("You will be given clues about ancient wonders of the world.")
        print("You have 3 guesses per wonder. Get it right to score a point!")
        print("="*self.menu_width)
        
        # Play through all wonders in random order
        wonder_list = list(self.wonders.keys())
        random.shuffle(wonder_list)
        
        for wonder in wonder_list:
            if not self.play_wonder_round(wonder):
                break  # User chose to quit
        
        self.display_final_score()
    

    
    def check_if_guess_is_correct(self, guess, correct_answer, guesses, max_guesses):
        """Check if the user's guess is correct and handle the result."""
        if guess.lower() == 'quit':
            return 'quit'
        
        # Check for exact match first
        if guess.lower() == correct_answer.lower():
            print(f"\n🎉 CORRECT! You guessed it in {guesses} {'guess' if guesses == 1 else 'guesses'}!")
            print(f"The answer was: {correct_answer}")
            self.score += 1
            self.played_wonders.add(correct_answer)
            return 'correct'
        
        # Check for close match
        if self.text_comparison.is_close_match(guess, correct_answer):
            print(f"\n🎉 CORRECT! You guessed it in {guesses} {'guess' if guesses == 1 else 'guesses'}!")
            print(f"The answer was: {correct_answer}")
            print("(Close enough! Good job!)")
            self.score += 1
            self.played_wonders.add(correct_answer)
            return 'correct'
        else:
            remaining_guesses = max_guesses - guesses
            if remaining_guesses > 0:
                print(f"❌ Wrong! You have {remaining_guesses} {'guess' if remaining_guesses == 1 else 'guesses'} left.")
            else:
                print(f"❌ Wrong! You've used all your guesses.")
            return 'incorrect'
    
    def play_wonder_round(self, wonder):
        """Play a single round for one wonder."""
        clues = self.wonders[wonder]
        guesses = 0
        max_guesses = 3
        
        print(f"\n--- Wonder #{len(self.played_wonders) + 1} of {self.total_wonders} ---")
        
        for clue_index, clue in enumerate(clues):
            print(f"\nClue {clue_index + 1}: {clue}")
            
            while guesses < max_guesses:
                guess = input(f"\nEnter your guess (or type 'quit' to end game): ").strip()
                guesses += 1
                
                result = self.check_if_guess_is_correct(guess, wonder, guesses, max_guesses)
                
                if result == 'quit':
                    return False  # Signal to quit the game
                elif result == 'correct':
                    return True
                elif result == 'incorrect' and guesses >= max_guesses:
                    break
        
        # If we get here, user didn't guess correctly
        print(f"\n💡 The correct answer was: {wonder}")
        print("Better luck next time!")
        self.played_wonders.add(wonder)
        return True
    
    def display_final_score(self):
        """Display the final score and game summary."""
        print("\n" + "="*self.menu_width)
        print("    GAME OVER!")
        print("="*self.menu_width)
        print(f"Final Score: {self.score} out of {self.total_wonders}")
        
        if self.score == self.total_wonders:
            print("🏆 PERFECT SCORE! You're an ancient wonders expert!")
        elif self.score >= self.total_wonders * 0.8:
            print("🌟 Excellent! You know your ancient wonders very well!")
        elif self.score >= self.total_wonders * 0.6:
            print("👍 Good job! You have solid knowledge of ancient wonders!")
        elif self.score >= self.total_wonders * 0.4:
            print("📚 Not bad! You're learning about ancient wonders!")
        else:
            print("📖 Keep studying! Ancient wonders are fascinating to learn about!")
        
        print("="*self.menu_width)

def main():
    """Main function to run the game."""
    print("Welcome to the Ancient Wonders of the World Guessing Game!")
    game = WondersGame()
    game.display_menu()

if __name__ == "__main__":
    main() 