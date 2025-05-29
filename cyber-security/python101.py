#!/bin/python

# print string
print("string and things:")
print("hello world!")
print("""hello, this is
      multiple line string""")
print("this is "+" a string")

print("\n") # new line

# maths
print("math time:")
print(50 + 50) # addition
print(50 - 50) # subtract
print(50 * 50) # multiply
print(50 / 50) # divide
print(50 + 50 - 50 * 50 / 50) # PEMDAS
print(50 % 6) # modulus
print(50 // 6) # number without leftover

print("\n")

# variable & method
print("fun with variable and method:")
quote = "I love python"
print(len(quote)) # length
print(quote.lower()) # lowercase
print(quote.upper()) # uppercase
print(quote.capitalize()) # capitalize first letter
print(quote.title())

name = "John" 
age = 29 # int int(29)
gpa = 3.7 # float float(3.7)

print(int(age))
print(int(29.9)) # does not round

print("my name is " + name + " and i am" + str(age) + "years old")

print("\n")

age += 1
print(age)

birthday = 1
age += birthday
print(age)

print("\n")

# function
print("now, some function:")
def who_am_i():
  name = "John"
  age = 29
  print("my name is " + name + " and i am" + str(age) + "years old")

who_am_i()

print("\n")

# adding in parameters
def add_one_hundread(num):
  print(num + 100)

add_one_hundread(100)

print("\n")

# addition in multiple parameters
def add(x, y):
  print(x + y)

add(7,7)
add(305,207)

print("\n")

# using return
def multiply(x, y):
  return x + y

print(multiply(7,7))

print("\n")

def square_root(x):
  return x ** .5

print(square_root(64))

print("\n")

# boolean expression (True or False)
print("boolean expression:")
bool1 = True
bool2 = 3 * 3 == 9
bool3 = False
bool4 = 3 * 3 != 9

print(bool1, bool2, bool3, bool4)
print(type(bool1))

bool5 = "True"
print(type(bool5))

print("\n")

# relational and boolean operators
greater_than = 7 > 5
less_than = 7 < 10
greater_than_equal_to = 7 >= 7
less_than_equal_to = 7 <= 7

print(greater_than, less_than, greater_than_equal_to, less_than_equal_to)

test_and = (7 > 5) and (5 < 7)
test_or = (7 > 5) or (5 < 7)
test_not = not True

print(test_and)

print("\n")

# conditional statement
print("conditional statement:")
def soda(money):
  if money >= 2:
    return "You can buy a soda."
  else:
    "no soda for you."

print(soda(3))
print(soda(1))

print("\n")

def alcohol(age, money):
  if (age >= 21) and (money >= 5):
    return "You can buy a beer."
  elif (age >= 21) and (money < 5):
    return "comeback with more money."
  elif (age < 21) and (money >= 5):
    return "nice try kid."
  else:
    return "no beer for you."

print(alcohol(21,5))
print(alcohol(21,4))
print(alcohol(20,4))

print("\n")

# lists
print("list have bracket:")
movies = ["when harry met sally","the hangover","the perks of being a wallflower",'the exorcist']

print(movies[0])
print(movies[0:3])
print(movies[1])
print(movies[:1])
print(movies[-1])
print(len(movies))

movies.append("jaws")
print(movies)

movies.pop()
print(movies)

movies.pop(1)
print(movies)

movies = ["when harry met sally","the hangover","the perks of being a wallflower",'the exorcist']
person = ["john","doe","leah"]
combined = zip(movies,person)
print(list(combined))

print("\n")

# tuples
print("tuple have parenthese and cannot change:")
grades = ("a","b","c","d","f")
print(grades[1])

print("\n")

# looping
print("for loop - start to finish iterate:")
vegetables = ["apple","orange","watermelon"]
for x in vegetables:
  print(x)

print("\n")

print("while loop - execute as long as true:")
i = 1
while i < 10:
  print(i)
  i += 1
