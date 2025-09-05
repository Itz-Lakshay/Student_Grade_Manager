class Student:
    def __init__(self,name,age,percentage):
        self.name = name.strip()
        self.age = age.strip()
        self.percentage = percentage.strip()
        self.grade = self.calculate_grade()
        
    def calculate_grade(self):
        per = float(self.percentage)
        if per >= 90:
            return "A"
        elif per >= 80:
            return "B"
        elif per >= 70:
            return "C"
        elif per >= 60:
            return "D"
        else:
            return "F"

    def add_student(self):
        with open("student.txt","a",encoding="utf-8") as f:
            f.write(f"{self.name}|{self.age}|{self.percentage}|{self.grade}\n")

    @staticmethod
    def display_students():
        with open("student.txt", "r", encoding="utf-8") as f:
            print("Name".ljust(15), "Age".ljust(5), "Percentage".ljust(12), "Grade")
            print("-" * 45)
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    name, age, percentage, grade = parts
                    print(name.ljust(15), age.ljust(8), percentage.ljust(12), grade)

    def delete_student(self):
        found = False
        with open("student.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        with open("student.txt", "w", encoding="utf-8") as f:
            for line in lines:
                parts = line.strip().split("|")
                if len(parts) >= 2:
                    name_in_file = parts[0].strip().lower()
                    age_in_file = parts[1].strip()
                    if name_in_file == self.name.lower().strip() and age_in_file == self.age.strip():
                        print(f"Deleted: {line.strip()}")
                        found = True
                        continue  # skip writing
                f.write(line)

        if not found:
            print("Student not found.")


    
    def search_student(self):
        search_name = (self.name).strip().lower()
        search_age = (self.age).strip()
        found = False

        with open("student.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) >= 2:
                    if parts[0].strip().lower() == search_name and parts[1].strip() == search_age:
                        print("Student Found:")
                        print("Name:", parts[0], "Age:", parts[1], "Percentage:", parts[2], "Grade:", parts[3])
                        found = True
        if not found:
            print("Student not found.")

    def modify_student(self):
        found = False
        with open("student.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        with open("student.txt", "w", encoding="utf-8") as f:
            for line in lines:
                parts = line.strip().split("|")
                if len(parts) >= 2:
                    name_in_file = parts[0].strip().lower()
                    age_in_file = parts[1].strip()
                    if name_in_file == self.name.lower() and age_in_file == self.age:
                        # Take new input
                        new_name = input("Enter new name: ").strip()
                        new_age = input("Enter new age: ").strip()
                        new_per = input("Enter new percentage: ").strip()

                        # ✅ Write updated line to file
                        grade = self.calculate_grade()  # Optional: recalculate if you don't trust user
                        f.write(f"{new_name}|{new_age}|{new_per}|{Student(new_name, new_age, new_per).grade}\n")

                        # ✅ Update the current object after writing
                        self.name = new_name
                        self.age = new_age
                        self.percentage = new_per
                        self.grade = Student(new_name, new_age, new_per).grade

                        print(f"Modified to: {self.name}|{self.age}")
                        found = True
                        continue
                f.write(line)

        if not found:
            print("Student not found.")


# o1 = Student("naini","89","99")
# o2 = Student("masao","7","5")
# o3 = Student("shinchan","5","0")

# o1.add_student()
# o2.add_student()
# o3.add_student()

# o3.display_students()

# o2.modify_student()

# o1.search_student()

# o3.display_students()

# o2.delete_student()
    
    

