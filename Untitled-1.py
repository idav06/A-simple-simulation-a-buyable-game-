#DATA TYPES
print("Geometrydash_file")
game_name="Geometrydash"
game_price=2.99
region="USA"
defualt_username="Player1"
payment_method=["credit card" , "debit card", "paypal", "bitcoin"]
game_store=["steam", "epic games", "gog", "origin", "uplay"]

#STORE SELECTION

selected_store=input ("Which game store would you like to buy the game from?").strip().lower()
print(f"Welcome to {selected_store.title }  ")
if selected_store in game_store:
    print(f"You have selected to buy the game from {selected_store}")
else:
    print("Invalid game store selected") 
while selected_store not in game_store:
    print("Invalid game store. Please try again")
    selected_store=input("Please select a valid game store: ").strip().lower()
    print("The game is called {game_name} and it cost ${game_price:. 2f} in the region of {region}")


#PAYMENT METHOD

selected_payment_method=input("Which payment method would you like to use?: ").strip().lower()

print(f"You can pay with: {', '.join(payment_method)}")
while selected_payment_method not in payment_method:
    selected_payment_method=input("Please select a valid payment method: ").strip().lower()
    if selected_payment_method not in payment_method:
        print("Invalid payment method selected. Please try again.")
print(f"You have selected to pay with {selected_payment_method}") 



#ELSE STATEMENTS

receipt=input("Would you like a receipt? (y/n): ").lower().strip()
if receipt == "y":
    print("You have chosen to get a receipt")
elif receipt == "n":
   print("You have chosen not to get a receipt")  

#ACCESS TO THE GAME

access=input("Do you want to access to the game? (y/n): ").lower().strip()
if access == "y":
    start_button = input("Type start: ").strip().lower()
    
    print("Welcome to Geometry Dash")

    if start_button == "start":
        print("You have started the game")
    else:
        print("You have not started the game")
else:
    print("You have chosen not to access the game")


#USERNAME VALIDATION    


ban_names = {name.lower() for name in ["Jose", "Josef", "Josefina", "Josefino", "Joseph", "Josephine", "Josephina", "Josephino", "Josiah", "Josie", "Joss", "Josselyn", "Jossie", "Josslyn", "Jossy"]}
while True:
    username = input("Username: ").strip().lower()
    if username not in ban_names:
        break                     
    print("That username is banned. Try another.")  

print(f"Welcome {username}, enjoy the game")

#CLOSE THE GAME

close=input("Do you want to close the game? (y/n): ").lower().strip()
if close== "y": 
    print ("The game is being closed")
elif close == "n": 
    print ("The game is not being closed, continue playing") 
else: 
    print ("Invalid input, please try again")   
    