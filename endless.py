# Revise Function for TypeWise

import helpers
import menu
import time

def endless():

    helpers.clear_screen()
    questions = helpers.shuffle_cards()

    start_time = time.time()

    misspelt = 0

    playing = True

    while playing == True:

        helpers.clear_screen()

        for question in questions:
            answer = input(f"{question}\n")
            misspelt += helpers.compare_sentences(answer, question, misspelt)

            choice = input("Press enter to continue playing or type \"stop\" to quit.\nOption: ").lower()
            helpers.clear_screen()

            if choice == "stop":
                playing = False
                break

    end_time = time.time()
    duration = end_time - start_time

    print(f"You lasted {duration:.2f} seconds, and misspelt {misspelt} letter/s!")
    input("Finished! Press enter to return to the menu...")

    return menu.menu()
