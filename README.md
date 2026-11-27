# CS50 Final Project: TypeWise
A command-line flashcard revision tool built using Python and SQLite that helps users memorise text by creating a typing test using your flashcards, with timing and accuracy tracking across several game modes.
 
## Features:
- Flashcard Sets: Stores flashcards in a SQLite database grouped into named sets, and lists the available sets in a formatted table for the user to choose from.
- Interactive Menu: A colourful terminal menu (built with Rich) lets users pick a game mode, and re-prompts on invalid input.
- Revise Mode: Goes through the cards in a random order, pausing after each one and showing how long it took and how many letters were mistyped.
- Speedrun Mode: Similar to Revise, but doesn't pause between cards and shows the total time and mistakes at the end.
- Endless Mode: Keeps cycling through the cards until the user chooses to stop, then shows the total time played and mistakes made.
- Permadeath Mode: Endless-style play where a single mistake ends the game, showing how long the player lasted and how many questions they survived.
- Random Order: Shuffles the cards in the chosen set each time so revision isn't predictable.
- Accuracy Checking: Compares the typed answer to the card character by character, counting wrong letters as well as missing or extra ones.
- Input Validation: Keeps asking until a valid menu option or flashcard set is chosen.
  
#
 
Developed as part of the curriculum for [Harvard University's CS50X: Introduction to Computer Science](https://cs50.harvard.edu/x/2025/project/)
