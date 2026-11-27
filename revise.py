# Revise Function for TypeWise

import helpers
import menu
import time

def revise():

    helpers.clear_screen()
    questions = helpers.shuffle_cards()
    for question in questions:

        misspelt = 0

        helpers.clear_screen()
        start_time = time.time()
        answer = input(f"{question}\n")

        misspelt += helpers.compare_sentences(answer, question, misspelt)

        end_time = time.time()
        duration = end_time - start_time

        print(f"You took {duration:.2f} seconds, and misspelt {misspelt} letter/s!")
        input("Press enter to continue...")

    input("Finished! Press enter to return to the menu...")

    return menu.menu()
