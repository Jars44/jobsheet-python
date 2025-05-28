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

sentence = "this is a sentence."

print(sentence[:4]) # first word
print(sentence[-9:-1]) # last word

print(sentence.split()) # split sentence by delimiter (space)

sentence_split = sentence.split()
sentence_join = ' '.join(sentence_split)
print(sentence_join)
print('\n'.join(sentence_split))

quoteception = "i said, 'give me all the money'"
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
print("my favourite movie is {}.".format(movie))

def favourite_book(title, author):
    fav = "my favourite book is \"{}\", which is written by {}.".format(title, author)
    return fav

print(favourite_book("the great gatsby", "f. scoot fitzgerald"))

new_line()

