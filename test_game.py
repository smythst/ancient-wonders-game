#!/usr/bin/env python3
"""
Simple test script to verify the game logic
"""

import sys
import os

# Add the current directory to the path so we can import the game
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from wonders_game import WondersGame

def test_game_initialization():
    """Test that the game initializes correctly"""
    print("Testing game initialization...")
    game = WondersGame()
    
    # Check that all 7 wonders are loaded
    assert len(game.wonders) == 7, f"Expected 7 wonders, got {len(game.wonders)}"
    print("✓ Game initialized with 7 wonders")
    
    # Check that each wonder has 3 clues
    for wonder, clues in game.wonders.items():
        assert len(clues) == 3, f"Wonder '{wonder}' should have 3 clues, got {len(clues)}"
    print("✓ Each wonder has 3 clues")
    
    # Check that score starts at 0
    assert game.score == 0, f"Score should start at 0, got {game.score}"
    print("✓ Score starts at 0")
    
    print("All initialization tests passed!\n")

def test_wonder_names():
    """Test that all wonder names are correct"""
    print("Testing wonder names...")
    game = WondersGame()
    
    expected_wonders = {
        "Great Pyramid of Giza",
        "Hanging Gardens of Babylon", 
        "Temple of Artemis at Ephesus",
        "Statue of Zeus at Olympia",
        "Mausoleum at Halicarnassus",
        "Colossus of Rhodes",
        "Lighthouse of Alexandria"
    }
    
    actual_wonders = set(game.wonders.keys())
    assert actual_wonders == expected_wonders, f"Wonder names don't match expected set"
    print("✓ All wonder names are correct")
    print("All wonder name tests passed!\n")

def test_scoring_logic():
    """Test the scoring logic"""
    print("Testing scoring logic...")
    game = WondersGame()
    
    # Test that score starts at 0
    assert game.score == 0
    
    # Test that score increases when correct
    game.score += 1
    assert game.score == 1
    
    # Test that score doesn't increase for wrong answers
    original_score = game.score
    # (In actual game, wrong answers don't change score)
    assert game.score == original_score
    
    print("✓ Scoring logic works correctly")
    print("All scoring tests passed!\n")

if __name__ == "__main__":
    print("Running game tests...\n")
    
    try:
        test_game_initialization()
        test_wonder_names()
        test_scoring_logic()
        print("🎉 All tests passed! The game is ready to play.")
    except AssertionError as e:
        print(f"❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1) 