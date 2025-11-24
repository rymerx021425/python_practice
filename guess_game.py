print ("Welcome to Guess Game!")
name= input("May I know your name user? ")
print (f"We are glad on playing our game, {name}")
while True:
    fave_number= input("Can you guess my favorite number (1-20)?")
    if fave_number == "14":
        print (f"Conratulations {name}! You've got it right.")
        break
    elif fave_number > "20":
        print ("Invalid choices. Please try again")
    else:
     print ("Sorry please try again.")
    