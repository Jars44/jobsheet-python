#!/bin/python

import sys # system functions and parameter

from datetime import datetime
print(datetime.now())

from datetime import datetime as dt # importing with an alias
print(dt.now())

def new_line():
    print('\n')

new_line()

# advanced strings
print("advanced strings:")
my_name = "john"
print(my_name[0]) # first initial
print(my_name[-1]) # last letter

sentence = "\nthis is a sentence."

print(sentence[:4]) # first word
print(sentence[-9:-1]) # last word

print(sentence.split()) # split sentence by delimiter (space)

sentence_split = sentence.split()
sentence_join = ' '.join(sentence_split)
print(sentence_join)
print('\n'.join(sentence_split))

quoteception = "\ni said, 'give me all the money'"
print(quoteception)

quoteception = "i said, \"give me all the money\""

print("A" in "apple")
letter = "a"
word = "apple"
print(letter.lower() in word.lower()) # improved - case insensitive

word_two = "bingo"
print((letter.lower() in word.lower()) and not (letter.lower() in word_two.lower()))

to_much_space = "           hello           "
print(to_much_space.strip())

full_name = "ohn doe"
print(full_name.replace("ohn", "john"))
print(full_name.find("doe"))

movie = "the hangover"
print("\nmy favourite movie is {}.".format(movie))

def favourite_book(title, author):
    fav = "\nmy favourite book is \"{}\", which is written by {}.".format(title, author)
    return fav

print(favourite_book("the great gatsby", "f. scoot fitzgerald"))

new_line()

# dictionaries
print("dictionaries are keys and value:")
drinks = {"white russians": 7, "old fashion": 10, "lemon drop": 8, "buttery nipple": 6} # drink is key, price is value
print(drinks)

new_line()

employees = {"finance": ["bob", "linda", "tina"], "it": ["gene", "louise", "teddy"], "hr": ["jimmy jr.", "mort"]}
print(employees)

employees['legal'] = ["mr frond"] # add new key: value pair
print(employees)

employees.update({"sales": ["andie", "ollie"]})
print(employees)

new_line()

drinks['white russians'] = 8
print(drinks)

print(drinks.get("white russians"))
print(drinks.get("martini"))
print(drinks["white russians"])

new_line()

# list and dictionaries
movies = ["when harry meet sally", "the hangover", "the perks of being wallflower", "the exorcist"]
person = ["heath", "bob", "leah", "jeff"]
combined = zip(movies, person)
movies_dictionary = {key: value for key, value in combined}

print(movies_dictionary)