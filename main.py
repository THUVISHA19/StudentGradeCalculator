import csv
import matplotlib.pyplot as plt

# ---------------- GPA Scale ----------------
def get_gpa(percentage):
    if percentage >= 90:
        return "A", 4.0
    elif percentage >= 80:
        return "B", 3.0
    elif percentage >= 70:
        return "C", 2.0
    elif percentage >= 60:
        return "D", 1.0
    else:
        return "F", 0.0

# ---------------- Grade Calculation ----------------
def calculate_grade(assignments, quizzes, midterm, final,
                    w_assign=0.2, w_quiz=0.2, w_mid=0.3, w_final=0.3):
    total = (assignments * w_assign +
             quizzes * w_quiz +
             midterm * w_mid +
             final * w_final)
    letter, gpa = get_gpa(total)
    return total, letter, gpa

# ---------------- Save to CSV ----------------
def save_to_csv(name, total, letter, gpa, filename="grades.csv"):
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, total, letter, gpa])

# ---------------- Show Statistics ----------------
def show_statistics(filename="grades.csv"):
    try:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            data = list(reader)

        if not data:
            print("⚠ No records found.")
            return

        percentages = [float(row[1]) for row in data]

        avg = sum(percentages) / len(percentages)
        highest = max(percentages)
        lowest = min(percentages)

        print("\n📊 CLASS STATISTICS")
        print(f"Average Score: {avg:.2f}%")
        print(f"Highest Score: {highest:.2f}%")
        print(f"Lowest Score: {lowest:.2f}%")

    except FileNotFoundError:
        print("⚠ No grades file found yet. Add some students first!")

# ---------------- Show Graph ----------------
def show_graph(filename="grades.csv"):
    try:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            data = list(reader)

        if not data:
            print("⚠ No records found.")
            return

        names = [row[0] for row in data]
        percentages = [float(row[1]) for row in data]

        plt.figure(figsize=(8, 5))
        plt.bar(names, percentages, color="skyblue")
        plt.xlabel("Students")
        plt.ylabel("Final Percentage")
        plt.title("Student Performance")
        plt.ylim(0, 100)  # y-axis from 0 to 100
        plt.show()

    except FileNotFoundError:
        print("⚠ No grades file found yet. Add some students first!")

# ---------------- Main Program ----------------
if __name__ == "__main__":
    print("📘 Student Grade Calculator")
    name = input("Enter student name: ")
    assignments = float(input("Enter assignment score (0-100): "))
    quizzes = float(input("Enter quiz score (0-100): "))
    midterm = float(input("Enter midterm score (0-100): "))
    final = float(input("Enter final exam score (0-100): "))

    total, letter, gpa = calculate_grade(assignments, quizzes, midterm, final)

    print("\n--- RESULT ---")
    print(f"Student: {name}")
    print(f"Final Percentage: {total:.2f}%")
    print(f"Grade: {letter}, GPA: {gpa:.2f}")

    # Save the record
    save_to_csv(name, total, letter, gpa)
    print("✅ Record saved to grades.csv")

    # Show class statistics
    show_statistics()

    # Show graph of all scores
    show_graph()

