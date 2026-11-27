# Menu function for TypeWise

from rich.console import Console
from rich.table import Table
import helpers
import revise
import speedrun
import endless
import permadeath
import os

def menu():

    helpers.clear_screen()

    options = Table(title="TypeWise: A handy CLI revision tool.")

    options.add_column("Game", style="magenta")
    options.add_column("Description", style="cyan")

    options.add_row("1: Revise", "Randomly progress through your cards - pausing after each - until you reach the end")
    options.add_row("2: Speedrun", "Similar to revise but doesn't pause until the end.")
    options.add_row("3: Endless", "Endlessly progress through your cards until you wish to quit.")
    options.add_row('4: "Permadeath"', "Endless except a single mistake will end the game.")

    console = Console()
    console.print(options)

    choice = input("Please select a corresponding number to the game you wish to play: ")

    if choice == '1':
        helpers.clear_screen()
        revise.revise()

    elif choice == '2':
        helpers.clear_screen()
        speedrun.speedrun()

    elif choice == '3':
        helpers.clear_screen()
        endless.endless()

    elif choice == '4':
        helpers.clear_screen()
        permadeath.permadeath()
    else:
        helpers.clear_screen()
        return menu() # Recursively recall menu
