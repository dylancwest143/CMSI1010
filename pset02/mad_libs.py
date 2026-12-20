# ----------------------------------------------------------------------
# This is the file mad_libs.py
#
# The intent is to give you practice writing a complete, interactive
# Python program using a lot of Python data types, especially lists,
# sets, and dictionaries.
#
# Remove ALL of the existing comments in this file prior to submission.
# You can, and should, add your own comments, but please remove all the
# comments that are here now.
#
# Things to do:
#
# Define a bunch of templates in which some of the words begin with a colon (:).
# The words that begin with a colon are the words that you will ask the user
# to fill in. An example of a template is:
#
#     "The :color :animal :action over the :adjective :plant."
#
# You should define a list of at least 10 templates. Be creative!
#
# Your app should begin by selecting a random template. Then, for each word
# that begins with a colon in the template, prompt the user for a word
# that fits the description. Make sure that their input is between 1 and 30
# characters long, to prevent them from making too much of a mess of things.
#
# After the user has filled in all of the words, print the completed
# template with the user's words filled in. Then after a blank line, print
# a line crediting the author of the template. Then, print a couple of blank
# lines and ask them if they want to play again. If they say "yes" (or "sí"
# or "oui") or any acceptable version of an affirmative answer, start over
# with a new random template. Otherwise, say "no", print "Thanks for playing!"
# and exit the program.
#
# Here are some constraints:
#
#   1. The templates should be a list of dictionaries, in which each entry
#      has a "text" fields and an "author" field. The "text" field should
#      contain the template string, and the "author" field should contain
#      the name of the person who wrote the template.
#
#   2. The possible "yes" answers should be stored in a set.
# ----------------------------------------------------------------------

import random


templates = [
    {"text": "The :color :animal :action over the :adjective :plant.", "author": "Dylan"},
    {"text": "The :breed dog :preference :food: at :time on :day of the week.", "author": "Dylan"},
    {"text": "The :age :gender likes to do :hobby :frequency.", "author": "Dylan"},
    {"text": "The :adjective :noun :verb :adverb.", "author": "Dylan"},
    {"text": "The :year student studies :major at :college", "author": "Dylan"},
    {"text": "The :relativename does a :scaleofgood job of being a :relationship.", "author": "Dylan"},
    {"text": "The oomf :name always speaks :levelofpositivity about :genre of :typeofmedia.", "author": "Dylan"},
    {"text": "The :socialmediaplatform has a :adjective :creatorname who I :verb :adverb.", "author": "Dylan"},
    {"text": "The :streamingplatform has a :movie/show that is :adjective and :adjective.", "author": "Dylan"},
    {"text": "The :sport has the :teamname from :area that is :adjective and :adjective.", "author": "Dylan"},
]

template = random.choice(templates)
for key in template["text"].split():
    if key.startswith(":"):
        user_input = input(f"Please enter a {key[1:]}: ")
        while len(user_input) < 1 or len(user_input) > 30:
            user_input = input(f"Please enter a {key[1:]} (1-30 characters): ")
        template["text"] = template["text"].replace(key, user_input, 1)
print(template["text"])
print(f"\nTemplate by: {template['author']}\n")
print("Do you want to play again?")
answer = input().lower()
yes_answers = {"yes", "sí", "oui", "y", "yeah", "yep", "sure", "ok", "okay"}
while answer in yes_answers:
    template = random.choice(templates)
    for key in template["text"].split():
        if key.startswith(":"):
            user_input = input(f"Please enter a {key[1:]}: ")
            while len(user_input) < 1 or len(user_input) > 30:
                user_input = input(f"Please enter a {key[1:]} (1-30 characters): ")
            template["text"] = template["text"].replace(key, user_input, 1)
    print(template["text"])
    print(f"\nTemplate by: {template['author']}\n")
    print("Do you want to play again?")
    answer = input().lower()
print("Thanks for playing!")

