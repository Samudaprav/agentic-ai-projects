'''import requests

response = requests.get("https://api.agify.io/?name=samuda")

data = response.json()

print(data)

import requests
response = requests.get("https://api.agify.io/?name=praveen")

data = response.json()
print(data)'''

import requests
def predict_age():
    name = input("Enter name:")
    url = f"https://api.agify.io/?name={name}"
    response = requests.get(url)
    data = response.json()
  
    print("Predicted age:", data.get("age"))
    
def favourite_food():
    foods = ["Biriyani","Paneer","Idli","Dosa","Chicken"]
    print("your favourite food")
    for food in foods:
        print("-",food)
while True:
    print("\n what do you want")
    print("1 - predict age")
    print("2 - show favourite foods")
    print("3 - Exit")
    
    choice = input("Enter choice")
    if choice == "1":
        predict_age()
    elif choice =="2":
        favourite_food()
    elif choice =="3":
        print("Goodbye")
        break
    else:
        print("invalid choice")