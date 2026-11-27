# Functions to assit main.py

from random import randint, shuffle
from rich.console import Console
from rich.table import Table
from cs50 import SQL
import os



def connect_sql():
    db = SQL("sqlite:///flashcards.db")
    return db



def list_sets():
    db = connect_sql()
    sets = db.execute("SELECT DISTINCT(cardSet) FROM cards")

    table = Table()
    table.add_column("Sets Avaliable: ", style="cyan")

    # ChatGPT helped with this block:
    for s in sets:
        table.add_row(s['cardSet'])

    console = Console()
    console.print(table)

    return sets



def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')



def choose_set():

    while True:

        clear_screen()
        sets = list_sets()
        set_names = [s["cardSet"] for s in sets] # <-- ChatGPT helped with this line

        card_set = input("Which set would you like to play: ")

        if card_set in set_names:
            return card_set

        else:
            print("Please pick a valid option...")





def shuffle_cards():
    card_set = choose_set()

    db = connect_sql()
    max_questions = db.execute("SELECT id FROM cards WHERE cardSet = ?", card_set)

    # ChatGPT helped with this line:
    ids = [row['id'] for row in max_questions]

    shuffle(ids)

    shuffled_questions = []

    for id in ids:
        shuffled_question = db.execute("SELECT * FROM cards WHERE id = ?", id)
        shuffled_questions.append(shuffled_question[0]['question'])

        # This is how you would print out a question
        # print(questions[0]['question'])

    return shuffled_questions



def compare_sentences(answer, question, misspelt):

    # Find now once, not many times over in the loop
    question_len = len(question)

    # Compare up to the length of the shorter string
    for a_char, q_char in zip(answer, question):
        if a_char != q_char:
            misspelt += 1

    # Count missed or extra letters as a mistake (ChatGPT assisted partially)
    misspelt += abs(len(answer) - len(question))

    return misspelt

