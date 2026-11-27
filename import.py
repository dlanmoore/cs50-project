import helpers
import csv

def import_csv():

    questions = []

    db = helpers.connect_sql()

    csv_path = input("Path to CSV: ")
    set_name = input("Name for the flashcard set: ")

    with open(csv_path, mode = 'r') as csv_data:
        csv_read = csv.reader(csv_data)
        for lines in csv_read:
            questions.append(lines["questions"])

    for question in questions:
        db.execute("INSERT INTO cards ('question', 'cardSet') VALUES = (?, ?)", questions[i], set_name)

import_csv()
