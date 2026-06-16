class Student:
    def __init__(self, name, student_id, scores):
        self.name = name
        self.student_id = student_id
        self.scores = [float(s) for s in scores]

    def calculate_average(self):
        return sum(self.scores) / len(self.scores)

    def get_letter_grade(self):
        avg = self.calculate_average()
        if avg >= 90: return 'A'
        if avg >= 80: return 'B'
        if avg >= 70: return 'C'
        if avg >= 60: return 'D'
        return 'F'

    def to_file_format(self):
        # Pipe-delimited string: ID|Name|Score1|Score2|Score3|Avg|Grade
        avg = self.calculate_average()
        return f"{self.student_id}|{self.name}|{'|'.join(map(str, self.scores))}|{avg:.2f}|{self.get_letter_grade()}"

def main():
    students = []
    while True:
        try:
            name = input("Enter student name (or 'q' to quit): ")
            if name.lower() == 'q': 
                break
            
            s_id = input("Enter student ID: ")
            scores = []
            
            for i in range(3):
                score = float(input(f"Enter test score {i+1}: "))
                scores.append(score)
                
            students.append(Student(name, s_id, scores))
            
        except ValueError:
            print("Invalid input. Please enter numeric values for scores.")

    # Save to file
    with open("students.txt", "w") as f:
        for s in students:
            f.write(s.to_file_format() + "\n")
            
    print("Data saved to students.txt")

if __name__ == "__main__":
    main()
