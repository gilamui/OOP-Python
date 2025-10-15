#Easy Level
#Test Case 1
def evenOdd(number):
    return "The number is " + ("Even" if number % 2 == 0 else "Odd")

print(evenOdd(4))
print(evenOdd(7))

#Test Case 2
def positiveNegative(number):
    return "The number is " + ("Positive" if number > 0 else ("Negative" if number < 0 else "Zero"))

print(positiveNegative(10))
print(positiveNegative(-5))
print(positiveNegative(0))

#Medium Level
#Test Case 3
def anagramTest(word1,word2):
    return {"True" if sorted(word1) == sorted(word2) else "False"}

print(anagramTest("silent","listen"))
print(anagramTest("korea","japan"))

#Test Case 4
def factorialNum(number):
    return 1 if number == 0 else number * factorialNum(number-1)

print(factorialNum(5))
print(factorialNum(0))

#Hard Level
#Test Case 5
def palindromeNum(word):
    return "True "if word == word[::-1] else "False"

print(palindromeNum("racecar"))
print(palindromeNum("books"))

#Test case 6
def armstrongNum(num):
    s = str(num)
    return "True" if num == sum(int(d) ** len(s) for d in s) else "False"

print(armstrongNum(153))
print(armstrongNum(370))    
print(armstrongNum(123))    

#Expert Level
#Test Case 7
class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance: {self.balance}"
        else:
            return "Invalid deposit amount."
    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance: {self.balance}"
        else:
            return "Invalid withdrawal amount or insufficient funds"

account = BankAccount("Name")
print(account.deposit(1000))
print(account.withdraw(500))
print(account.withdraw(600))

#Test Case 8
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, grade):
        # Assuming the grade is a valid number for simplicity
        self.grades.append(grade)
        return f"Grade {grade} added."
    
    def get_average(self):
        if not self.grades:
            return f"Average grade: 0.0"
        
        total = sum(self.grades)
        average = total / len(self.grades)
        return f"Average grade: {average:.1f}"

# Test
student = Student("Alice")
print(student.add_grade(90))
print(student.add_grade(80))
print(student.add_grade(70))
print(student.get_average())