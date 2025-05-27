#!/bin/python

#print string
print("string and things:")
print("hello world!")
print("""hello, this is
      multiple line string""")
print("this is "+" a string")

print("\n") #new line

#maths
print("math time:")
print(50 + 50) #addition
print(50 - 50) #subtract
print(50 * 50) #multiply
print(50 / 50) #divide
print(50 + 50 - 50 * 50 / 50) #PEMDAS
print(50 % 6) #modulus
print(50 // 6) #number without leftover

print("\n")

#variable & method
print("fun with variable and method:")
quote = "I love python"
print(len(quote)) #length
print(quote.lower()) #lowercase
print(quote.upper()) #uppercase
print(quote.capitalize()) #capitalize first letter
print(quote.title())

name = "John" 
age = 29 #int int(29)
gpa = 3.7 #float float(3.7)

print(int(age))
print(int(29.9)) #does not round

print("my name is " + name + " and i am" + str(age) + "years old")

print("\n")

age += 1
print(age)

birthday = 1
age += birthday
print(age)

print("\n")

#function
print("now, some function:")
def who_am_i():
  name = "John"
  age = 29
  print("my name is " + name + " and i am" + str(age) + "years old")

who_am_i()

#adding in parameters
def add_one_hundread(num):
  print(num + 100)

add_one_hundread()

#addition in multiple parameters
def add(x,y):
  print(x + y)

add(7,7)
add(305,207)

