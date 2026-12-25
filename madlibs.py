# first the paragraph should be shown and 
# then the answer should be shown after the user has entered all the words.

print("Today I decided to take a (adj)_________ shortcut to work by riding a (noun)________ through the "
      "(plural noun) while loudly singing a (adj)_________ song. Everything went smoothly until a "
      "(animal) jumped out of a (noun)_________ and (past-tense verb)__________ straight onto my (body part)________. "
      "I tried to (verb)_________ away, but I accidentally dropped my (noun)__________, which bounced three times "
      "and landed inside a (adjective)_________ (noun)_________. By the time I arrived, my boss just stared at me, "
      "took a slow sip of (liquid)_________, and asked, \"Is that going to be on the (noun)_________?\"")

print("\nNow it's your turn to fill in the blanks!\n")

adj1 = input("Enter an adjective: ")
noun1 = input("Enter a noun: ")
plural_noun = input("Enter a plural noun: ")
adj2 = input("Enter an adjective: ")
animal = input("Enter an animal: ")
noun2 = input("Enter a noun: ")
past_tense_verb = input("Enter a past-tense verb: ")
body_part = input("Enter a body part: ")
verb = input("Enter a verb: ")
noun3 = input("Enter a noun: ")
adjective = input("Enter an adjective: ")
noun4 = input("Enter a noun: ")
liquid = input("Enter a liquid: ")
noun5 = input("Enter a noun: ")

print("\nHere's your completed story:\n")
print(f"Today I decided to take a {adj1} shortcut to work by riding a {noun1} through the"
      f"{plural_noun} while loudly singing a {adj2} song. Everything went smoothly until a "
      f"{animal} jumped out of a {noun2} and {past_tense_verb} straight onto my {body_part}. "
      f"I tried to {verb} away, but I accidentally dropped my {noun3}, which bounced three times "
      f"and landed inside a {adjective} {noun4}. By the time I arrived, my boss just stared at me, "
      f"took a slow sip of {liquid}, and asked, \"Is that going to be on the {noun5}?\"")