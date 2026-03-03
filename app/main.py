import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    while True:      
        
        sys.stdout.write("$ ")
        command = input()
        
        if command == "exit":
            break
        
        if(command.startswith("type ")):
            if(command[5:] == "echo" or command[5:] == "exit" or command[5:] == "type"):
                sys.stdout.write(f"{command[5:]} is a shell built-in\n")
            else:   
                sys.stdout.write(f"{command[5:]}: not found\n")
        
        else:
                    
            if(command.startswith("echo ")):
                sys.stdout.write(command[5:] + "\n")
        
            else:
                sys.stdout.write(f"{command}: command not found\n")
            
        pass
    

if __name__ == "__main__":
    main()
