import sys


def main():
    while(True):
        sys.stdout.write("$ ")
        # Captures the user's command in the "command" variable
        command = input()

        if command == "exit":
            sys.exit(0) 
        
        # Prints the "<command>: command not found" message
        print(f"{command}: command not found")
        pass


if __name__ == "__main__":
    main()

