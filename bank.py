def main():
    Greeting = input("How do you normally greet someone in your culture? ").strip()
    award(Greeting)

def award(words:str):
    if words.startswith("hello"):
        print("$0")
    elif words.startswith("h"):
        print("$20")
    else:
        print("$100")

main()
