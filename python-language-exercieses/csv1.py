
import csv

name = input("نام دانشجو را وارد کنید: ")
grade = input("نمره دانشجو را وارد کنید: ")

with open("grades.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([name, grade])

print("اطلاعات ذخیره شد")
