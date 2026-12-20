# ----------------------------------------------------------------------
# This is the file poker_game.py
#
# In this file, you will write a program that repeatedly prompts the user
# for a number of players in a poker game, then, if the input is valid,
# deals each player a 5-card hand then prints each hand and its poker
# classification.
#
# As in previous assignments, allow an input of "bye" or "exit" (after
# stripping and lowercasing the user's input) to quit the program.
#
# You will be graded on how carefully you handle invalid input. Your
# program should not crash or raise an exception if the user enters
# something that is not a valid number of players, or if the user
# enters a number of players that is not between 2 and 10. Instead,
# your program should print an error message and prompt the user again
# for a valid number of players.
#
# Remove ALL of the existing comments in this file prior to submission.
# You can, and should, add your own comments, but please remove all the
# comments that are here now.
#
# Remember that for this assignment, you will also be creating a module
# for cards in cards.py. You will have to figure out the import
# statement to use in this file to import the functions and classes
# you need from that module.
#
# Here is an example run:
#
# Enter the number of players(2-10): 10
# 9♦ 6♠ 5♥ 9♠ A♠ is a One Pair
# 6♦ 7♠ 5♦ Q♠ 2♠ is a High Card
# 2♥ 8♥ 4♥ 4♦ 3♣ is a One Pair
# K♥ 3♥ 10♠ J♦ 10♥ is a One Pair
# K♠ J♥ 4♣ 8♠ 7♦ is a High Card
# 6♣ 6♥ A♣ A♦ 3♦ is a Two Pair
# Q♣ A♥ J♠ K♦ 9♣ is a High Card
# 9♥ Q♦ 8♣ 7♣ 7♥ is a One Pair
# 5♣ 2♦ 10♦ K♣ 4♠ is a High Card
# 2♣ 8♦ J♣ 10♣ 5♠ is a High Card
#
# Enter the number of players(2-10): bye
# ----------------------------------------------------------------------
from cards import card
from cards import deal, poker_classification
while True:
    num_players = input("Enter the number of players(2-10): ").strip().lower()
    if num_players in ["bye", "exit"]:
        break
    try:
        num_players = int(num_players)
        if num_players < 2 or num_players > 10:
            print("Error: Number of players must be between 2 and 10.")
            continue
    except ValueError:
        print("Error: Please enter a valid integer.")
        continue

    hands = deal(num_players, 5)
    for hand in hands:
        classification = poker_classification(hand)
        hand_str = ' '.join(str(card) for card in hand)
        print(f"{hand_str} is a {classification}")
