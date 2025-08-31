import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt
import time as t

data = pd.read_csv("AI-Data.csv")

ch = -1
while True:
    print("\n--- Student Performance Graph Menu ---")
    print("0. Exit")
    print("1. Marks Class Count Graph")
    print("2. Marks Class Semester-wise Graph")
    print("3. Marks Class Gender-wise Graph")
    print("4. Marks Class Nationality-wise Graph")
    print("5. Marks Class Grade-wise Graph")
    print("6. Marks Class Section-wise Graph")
    print("7. Marks Class Topic-wise Graph")
    print("8. Marks Class Stage-wise Graph")
    print("9. Marks Class Absent Days-wise")
    print("10. No Graph\n")

    try:
        ch = int(input("Enter Choice: "))
    except ValueError:
        print("❌ Invalid input. Please enter a number.")
        continue

    if ch == 0:
        print("✅ Exiting program...")
        t.sleep(1)
        break

    elif ch == 1:
        sb.countplot(x='Class', data=data)
        plt.title("Marks Class Count Graph")
        plt.show()

    elif ch == 2:
        sb.countplot(x='Class', hue='Semester', data=data)
        plt.title("Marks Class Semester-wise Graph")
        plt.show()

    elif ch == 3:
        sb.countplot(x='Class', hue='gender', data=data)
        plt.title("Marks Class Gender-wise Graph")
        plt.show()

    elif ch == 4:
        sb.countplot(x='Class', hue='NationalITy', data=data)
        plt.title("Marks Class Nationality-wise Graph")
        plt.show()

    elif ch == 5:
        sb.countplot(x='Class', hue='GradeID', data=data)
        plt.title("Marks Class Grade-wise Graph")
        plt.show()

    elif ch == 6:
        sb.countplot(x='Class', hue='SectionID', data=data)
        plt.title("Marks Class Section-wise Graph")
        plt.show()

    elif ch == 7:
        sb.countplot(x='Class', hue='Topic', data=data)
        plt.title("Marks Class Topic-wise Graph")
        plt.show()

    elif ch == 8:
        sb.countplot(x='Class', hue='StageID', data=data)
        plt.title("Marks Class Stage-wise Graph")
        plt.show()

    elif ch == 9:
        sb.countplot(x='Class', hue='StudentAbsenceDays', data=data)
        plt.title("Marks Class Absent Days-wise Graph")
        plt.show()

    elif ch == 10:
        print("ℹ️ No Graph selected.")
        t.sleep(1)

    else:
        print("❌ Invalid choice. Please try again.")
