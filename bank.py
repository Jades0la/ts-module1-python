def main():
    Greeting = input("How do you normally greet someone in your culture? ")
    award(Greeting)

def award(words:str):
    if words.lower().startswith("hello"):
        print("$0")
    elif words.lower().startswith("h"):
        print("$20")
    else:
        print("$100")

main()
