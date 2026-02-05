import os
import subprocess
import sys

builtins = ["echo", "exit", "type"]

def find_executable(name):
    path_env = os.environ.get("PATH", "")
    path_dirs = path_env.split(os.pathsep)
    for directory in path_dirs:
        full_path = os.path.join(directory, name)
        if os.path.exists(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None

def main():
    while(True):
        sys.stdout.write("$ ")
        # Captures the user's command in the "command" variable
        user_input = input()
        args = user_input.split()
        command = args[0]

        # exit
        if command == "exit" and len(args) == 1:
            sys.exit(0) 

        # echo the text after the "echo" command
        elif command == "echo":
            print(" ".join(args[1:]))

        elif command == "type" and len(args) == 2:
            command_name = args[1]
            if command_name in builtins:
                print(f"{command_name} is a shell builtin")
            else:
                full_path = find_executable(command_name)
                if full_path:
                    print(f"{command_name} is {full_path}")
                else:
                    print(f"{command_name}: not found")

        # Prints the "<command>: command not found" message for unrecognized commands
        else:
            full_path = find_executable(command)
            if full_path:
                try:
                    subprocess.run(args, executable=full_path)
                except Exception as e:
                    print(f"Error executing {command}: {e}")
            else:
                print(f"{command}: command not found")

if __name__ == "__main__":
    main()
