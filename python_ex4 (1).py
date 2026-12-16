import math
def circle_area(r):
    return math.pi*r*r
area = circle_area(7)
print(f"Area of circle:{area:.2f}")

def max_of_three(a,b,c):
    if(a>b and b>c):
        larget=a
    elif(b>c and b>a):
        largest=b
    else:
        largest=c
    return largest
print(max_of_three(12,45,30))

def cgpa_to_percent(cgpa,factor=10):
    return cgpa*factor

print(f"{cgpa_to_percent(8.6):.2f}%")
print(f"{cgpa_to_percent(8.6, 9.5):.2f}%")

def count_vowels(text):
    count=0
    for ch in text.lower():
        if ch in "aeiou":
            count+=1
    return count
s1 = "hello world"
s2 = "I am a student"
s3 = "information technology"
print(f"{s1} -> {count_vowels(s1)} vowels")
print(f"{s2} -> {count_vowels(s2)} vowels")
print(f"{s3} -> {count_vowels(s3)} vowels")

def summary(numbers):
    low=min(numbers)
    high=max(numbers)
    avg=sum(numbers)/len(numbers)
    return low,high,avg
data = [23,45,12,67,34,89]
minimum,maximum,average=summary(data)
print("Minimum:",minimum)
print("Maximum:",maximum)
print(f"Average: {average:.2f}")

import random
double=0
for roll_num in range(1,11):
    d1=random.randint(1,6)
    d2=random.randint(1,6)
    if d1==d2:
        doubles+=1
        print(f"Roll {roll_num}:({d1},{d2})->double")
    else:
        print(f"Roll {roll_num}:({d1},{d2})")

print(f"\nTotal doubles in 10 rolls:{double}")

with open("todo.txt","w") as f:
    f.write("Finish C++ assignment\n")
    f.write("Practice 3 LeetCode problems\n")
    f.write("Revise notes\n")
with open("todo.txt","a") as f:
    f.write("Push code to GitHub\n")
with open("todo.txt","r") as f:
    lines=f.readlines()
for i,line in enumerate(lines, 1):
    print(f"{i}.{line.strip()}")

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input.Please enter a number")
a=get_number("Enter n1: ")
b=get_number("Enter n2: ")
print("Sum:",a+b)

try:
    a = float(input())
    b = float(input())
    print("Result:",a/b)
except ValueError:
    print("invalid input.Please enter number")
except ZeroDivisionError:
    print("cannot divide by zero")

def accuracy(actual, predicted):
    correct=0
    for i in range(len(actual)):
        if actual[i]==predicted[i]:
            correct+=1
    return (correct/len(actual))*100
actual=["rock","paper","scissors","rock","paper"]
predicted=["rock","paper","rock","rock","scissors"]
print(accuracy(actual, predicted))


quiz = {
    "What does AI stand for?":"artificial intelligence",
    "Which language are we learning?":"python",
    "What is the output of 2 + 2?":"4",
    "Which data structure stores key-value pairs?":"dictionary",
    "What is used to define a function in Python?":"def"
}
def ask(question,answer):
    user_answer=input(question + " ")
    if user_answer.strip().lower() == answer.strip().lower():
        return True
    else:
        return False
score=0
for question,answer in quiz.items():
    if ask(question,answer):
        print("Correct")
        score+=1
    else:
        print("Wrong")
name=input("Enter your name: ")
with open("scores.txt","a") as file:
    file.write(name+"-"+str(score)+"/5\n")
print("Your score:",score,"/5")
if score==5:
    print("Excellent")
elif score>=3:
    print("Good")
else:
    print("Keep practising")



