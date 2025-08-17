import random

name_string = input("Give me everybody's names, separated by a comma: ")
names = name_string.split(',')

# print(names)

names_length = len(names)
random_name = random.randint(0, names_length - 1)
person_whole_pay = names[random_name].title()
# or
# person_whole_pay = random.choice(names).title()
print(person_whole_pay + " is going to buy the meal today")

