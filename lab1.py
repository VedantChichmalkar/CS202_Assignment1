# Global variables
STUDENT = "Vedant"
ROLL_NO = 22110282

def introduce(student_name: str, roll: int) -> str:
    return f"My name is {student_name} and my roll number is {roll}."

def square_numbers(numbers: list[int]) -> None:
    print("\nSquares of numbers:")
    for num in numbers:
        print(f"{num}^2 = {num * num}")

def list_subjects(subjects: list[str]) -> None:
    print("\nSubjects enrolled:")
    for subject in subjects:
        print(f"- {subject}")

class Vehicle:
    def __init__(self, name: str, wheels: int) -> None:
        self.name = name
        self.wheels = wheels

    def description(self) -> None:
        print(f"{self.name} has {self.wheels} wheels.")

    def change_wheels(self, new_wheels: int) -> None:
        self.wheels = new_wheels
        print(f"{self.name} now has {self.wheels} wheels.")

if __name__ == "__main__":
    print(introduce(STUDENT, ROLL_NO))
    nums = [1, 3, 5, 7]
    square_numbers(nums)
    subjects = ["CS202", "Math", "OS"]
    list_subjects(subjects)
    car = Vehicle("Car", 4)
    car.description()
    car.change_wheels(6)
    car.description()