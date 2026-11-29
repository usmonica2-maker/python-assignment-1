#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Task 1: Variable Declaration and Data Types
age=28
print(age,type(age))

hourly_pay=26.50
print(hourly_pay,type(hourly_pay))

city="Providence"
print(city,type(city))

is_student=True
print(is_student,type(is_student))


# In[2]:


#Task 2: String Manipulation 
message= "Hello Monica"
print(message, type(message))
print(message.upper())

print(message.lower())

print(message.replace("Hello", "Hi"))


# In[3]:


#Task 3: Basic Operations 
a=20
b=5
print(a+b)

print(a-b)

print(a*b)

print(a/b)

print(a%b)

print(a**b)

#Comparison Operations
print(a>b)

print(a<b)

print(a==b)

print(a!=b)

print(a>=b)

print(a<=b)

#Logical Operations
print(a>20 and b>5)

print(a>20 or b>5)

print(not (20>5))


# In[4]:


#Task 4: Data Collections

#List
my_list=['pink', 'blue', 'yellow']
my_list.append('purple')
print(my_list[0])

#Dictionary
my_dict={"name": "Monica", "age":28}
print(my_dict["age"])

#Tuple
my_tuple=(50,60,70)
print(my_tuple[1])

#Set
my_set={15,18,20}
print(my_set)


# In[5]:


#Task 5: Expression Combination

#python

x=20
y=8
z=2

result=(x+y)*z
print(result)


# In[ ]:




