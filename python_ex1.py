print("Hello World")

name=input()
department=input()
age=int(input())
CGPA=float(input())
print(f"I am {name} from {department}, age {age}, CGPA {CGPA}")

print(type(2026))
print(type(98.5))
print(type("2026"))
print(type(False))
print(type(3>2))

sub1=float(input())
sub2=float(input())
sub3=float(input())
total=sub1+sub2+sub3
avg=total/3
print(f"{avg:.2f}")

cel=int(input())
fahrenheit=cel*(9/5)+32
print(f"{fahrenheit:.2f} F")

len=int(input())
breadth=int(input())
area=len*breadth
perimeter=2*(len+breadth)
print(area)
print(perimeter)

n=int(input())
hrs=n//60
mins=n%60
print(f"{hrs} hours and {mins} minutes")


a=15
b=40
a,b=b,a
print(f"a={a},b={b}")

P=int(input())
R=int(input())
T=int(input())
SI=(P*R*T)/100
total_amount=P+SI
print(SI)
print(total_amount)

attendance=int(input())
internal_marks=int(input())
if(attendance>=75 and internal_marks>=20):
    print("True")
else:
    print("False")

predictions=int(input())
images=int(input())
accuracy=(predictions/images)*100
print(f"{accuracy}%")

days=int(input())
cost_per_day=int(input())
special_dinners=int(input())
food_cost = days * cost_per_day
special_cost = special_dinners * 60
subtotal = food_cost + special_cost
gst = subtotal * 0.05
grand_total = subtotal + gst
print(f"food cost:{food_cost:.2f}")
print(f"special dinner cost:{special_cost:.2f}")
print(f"GST:{gst:.2f}")
print(f"grand total:{grand_total}")




