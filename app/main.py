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
            command_name = command[5:]
            if command_name in builtins:
                print(f"{command_name} is a shell builtin")
            else:
                path_env = os.environ.get("PATH", "")
                path_dirs = path_env.split(os.pathsep)
                found = False
                for directory in path_dirs:
                    full_path = os.path.join(directory, command_name)
                    if os.path.exists(full_path) and os.access(full_path, os.X_OK):
                        print(f"{command_name} is {full_path}")
                        found = True
                        break
                if not found:
                    print(f"{command_name}: not found")

        # Prints the "<command>: command not found" message for unrecognized commands
        elif command not in builtins:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
