#!/usr/bin/env python
# coding: utf-8

# In[2]:


n=int(input())
if(n%2==0):
    print("Even")
else:
    print("Odd")



# In[3]:


n1=int(input())
n2=int(input())
n3=int(input())
if(n1>n2 and n1>n3):
    print(n1)
elif(n2>n1 and n2>n3):
    print(n2)
else:
    print(n3)



# In[6]:


n=int(input())
if(n<=100):
    bill=0
elif(n>=101 and n<=200):
    bill=n*2.25
else:
    bill=100*2.25+(n-200)*4.50
print(f"{bill:.2f}")


# In[9]:


n=int(input())
if(n%4==0 and n%100!=0):
    print("leap year")
elif(n%400==0):
    print("leap year")
else:
    print("not a leap year")



# In[13]:


n=int(input())
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)


# In[15]:


count=0
for i in range(1,51):
    if(i%3 ==0 and i%5==0):
        count=count+1
print(count)


# In[16]:


n=int(input())
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)


# In[17]:


n=int(input())
count=0
while(n!=0):
    digit=n%10
    count=count+1
    n//=10
print(count)


# In[25]:


for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print("\n")





# In[28]:


n=int(input())
if n<=1:
    is_prime=False
else:
    is_prime=True
    for i in range(2,n):
        if n%i==0:
            is_prime=False
            break
if(is_prime):
    print("prime")
else:
    print("not prime")


# In[29]:


import random
secret=random.randint(1,50)
max_guess=7
for i in range(1,max_guess+1):
    guess=int(input())
    if guess>secret:
        print("too high")
    elif(guess<secret):
        print("too low")
    else:
        print(f"correct. you have used {i} guesses")
        break
else:
    print(f"you lost secret number is {secret}")


# In[ ]:




