# Revise Function for TypeWise

import helpers
import menu
import time

def speedrun():

    helpers.clear_screen()
    questions = helpers.shuffle_cards()

    start_time = time.time()

    misspelt = 0

    for question in questions:

        helpers.clear_screen()
        answer = input(f"{question}\n")
        misspelt += helpers.compare_sentences(answer, question, misspelt)

    end_time = time.time()

    duration = end_time - start_time

    print(f"You took {duration:.2f} seconds, and misspelt {misspelt} letter/s!")
    input("Finished! Press enter to return to the menu...")

    return menu.menu()
