import sys

def main():
    while(True):
        sys.stdout.write("$ ")
        # Captures the user's command in the "command" variable
        command = input()

        # exit
        if command == "exit":
            sys.exit(0) 

        # echo the text after the "echo" command
        elif command.startswith("echo"):
            print(command[5:])

        # Prints the "<command>: command not found" message for unrecognized commands
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
