
import csv
from datetime import date

def calculate_average():
    grades = []

    with open("grades.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            grades.append(float(row[1]))

    average = sum(grades) / len(grades)

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("Date: " + str(date.today()) + "\n")
        file.write("Average: " + str(average))

    print("گزارش ذخیره شد")


calculate_average()
