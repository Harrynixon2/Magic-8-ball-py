import random

name = "harry"
question = ["Does water make wine?", "Can money change people?", "will there be a world war 3?", "Does pineaple belong on pizza?"]
questions = random.choice(question)
random_number = random.randint(1,15)
if name == "":
  print(f"Question: {questions}" )
else:
  print(f"{name} asks: {questions}")
#print(random_number)
if random_number == 1:
  answer = "Yes-definitely"
elif random_number == 2:
  answer ="It is decidedly so"
elif random_number == 3:
  answer ="Without a doubt"
elif random_number == 4:
  answer ="Reply hazy, try again"
elif random_number == 5:
  answer ="Ask again later"
elif random_number == 6:
  answer ="Better not tell you now"
elif random_number == 7:
  answer ="My sources say no"
elif random_number == 8:
  answer ="Outlook not so good"
elif random_number == 9:
  answer ="Very doubtful"
elif random_number == 10:
  answer = "Absolutely......NOT"
elif random_number == 11:
  answer = "Seems possible :)"
elif random_number == 12:
  answer = "You are asking so much. STOP"
elif random_number == 13:
  answer = "YES"
elif random_number == 14:
  answer = "Ask google it's free"
elif random_number ==15:
  answer = "NO"
else:
  answer ="Error"
print (f"Magic 8-Ball's answer: {answer}")

