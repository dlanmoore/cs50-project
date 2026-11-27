# Permadeath Mode

# Revise Function for TypeWise

import helpers
import menu
import time

def permadeath():

    helpers.clear_screen()
    questions = helpers.shuffle_cards()

    start_time = time.time()

    misspelt = 0

    question_count = 0

    while True:

        helpers.clear_screen()

        for question in questions:
            answer = input(f"{question}\n")
            misspelt += helpers.compare_sentences(answer, question, misspelt)

            end_time = time.time()
            duration = end_time - start_time

            helpers.clear_screen()

            question_count += 1

            if misspelt > 0:
                print(f"You lose! You lasted {duration:.2f} seconds and survived {question_count} questions!")
                input("Press enter to return to the menu...")
                return menu.menu()
