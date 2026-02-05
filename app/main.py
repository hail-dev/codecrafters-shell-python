import os
import sys

builtins = ["echo", "exit", "type"]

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

        elif command.startswith("type"):
            if command[5:] in builtins:
                print(f"{command[5:]} is a shell builtin")
            elif os.path.exists(command[5:]) and os.access(command[5:], os.X_OK):
                print(f"{command[5:]} is {os.path.abspath(command[5:])}")
            else:
                print(f"{command[5:]}: not found")

        # Prints the "<command>: command not found" message for unrecognized commands
        elif command not in builtins:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
