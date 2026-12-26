import sys

def main():
    arguments = sys.argv
    if len(arguments) !=2:
        print("incorrect number of arguments, expected number of arguments is 2")
        sys.exit()
    
    filename = sys.argv[1]
    if not filename.endswith(".py"):
            
        sys.exit("Not a python file")
        
    count = 0
    try:
        with open(filename) as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                if line.startswith("#"):
                    continue
                count += 1
    except FileNotFoundError:
        print("file not found")
        return
    print(count)


if __name__ == "__main__":
    main()

        


    