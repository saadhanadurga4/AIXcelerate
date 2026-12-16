word=input()
rev=word[::-1]
if word==rev:
    print("palindrome")
else:
    print("not palindrome")
    

s=input()
count=0
for ch in s.lower():
    if ch in "aeiou":
        count+=1
print(count)

email=input()
username,domain=email.split("@")
print(username)
print(domain)

marks=[56, 78, 91, 45, 67, 88, 39, 72]
print(max(marks))
print(min(marks))
total=sum(marks)
avg=total/8
print(f"{avg:.2f}")


roll_numbers = [105, 101, 103, 101, 108, 105, 110]
unique_rolls = []
for num in roll_numbers:
    if num not in unique_rolls:
        unique_rolls.append(num)

print(unique_rolls)


even = [n for n in range(1, 21) if n % 2 == 0]
odd = [n for n in range(1, 21) if n % 2 != 0]

print("Even numbers:", even)
print("Odd numbers:", odd)

phone_book = {
    "Asha": "9876543210",
    "Karthik": "9876543211",
    "Divya": "9876543212",
    "Rohan": "9876543213"
}name = input().strip()

if name in phone_book:
    print(phone_book[name])
else:
    print("Not found")

sentence = input("Enter a sentence: ")
words = sentence.lower().split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(f"{word}: {count}")

a = {"Python", "AI", "Drones", "Robotics"}
b = {"AI", "IoT", "Python", "Design"}

print("Shared:", a & b)
print("Either:", a | b)
print("Only a:", a - b)

spam_words = {"win", "free", "prize", "click", "offer", "lottery"}

message = input("Enter a message: ")
words = message.lower().split()

matched = [word for word in words if word in spam_words]
spam_count = len(matched)

if spam_count >= 2:
    print("SPAM")
else:
    print("NOT SPAM")

results = {
    "Asha": [88, 92, 79],
    "Ravi": [45, 60, 52],
    "Kiran": [35, 48, 41],
    "Meena": [95, 89, 97],
    "Arun": [70, 66, 58]
}

pass_count = 0
topper = ""
highest_total = -1

for name, marks in results.items():
    total = sum(marks)
    average = total / len(marks)
    
    if min(marks) >= 50:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        
    if total > highest_total:
        highest_total = total
        topper = name
        
    print(f"{name}: Total = {total}, Average = {average:.2f}, Result = {status}")

pass_percentage = (pass_count / len(results)) * 100

print("\nClass Topper:", topper, f"({highest_total})")
print(f"Pass Percentage: {pass_percentage:.2f}%")



