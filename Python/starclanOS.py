from datetime import datetime
time = datetime.now()
print("welcome to starclanOS blud")
user = input("Enter a username: ")
wd = "home"
totalDirs = ["home", "folder"]
dirNumber = len(totalDirs)
while True:
    if dirNumber == 3:
        if wd == "home":
            filesInDir = ("folder", {totalDirs[2]})
    if wd == "home":
        filesInDir = "folder"
    elif wd == "folder":
        filesInDir = "text file"
    elif wd == totalDirs[2]:
        filesInDir = "test"
    command = input("type a command. type help to see commands lol: ")
    if command == "help":
        print("~ list of commands ~\nhelp: displays this\nexit: exits\npwd: prints your current directory\ncd: change directory (does not work like in a normal OS, enter cd and THEN the directory)\nls: lists items in directory\npcf: prints contents of a file. works like the cd command\necho: says what you say (works like the cd command)\ncalc: enters a calculator\nwhoami: says who you are\nqeq: stands for quadratic equation. does quadratic equation stuff\ntime: tells the time\ninfofetch: like neofetch kinda")
    elif command == "exit":
        print("Bye-bye!")
        break
    elif command == "echo":
        echoinput = input("type something and i will repeat: ")
        print(echoinput)
    elif command == "calc":
        while True:
          smoothOperator = input("input an operator or press q to quit: + - / * ^ : ")
          # get it like the song teehee
          if smoothOperator == "q":
              print("okay bye ig")
              break
          calcnum1 = float(input("first number: "))
          calcnum2 = float(input("second number: "))
          if smoothOperator == "+":
              print(calcnum1 + calcnum2)
          elif smoothOperator == "-":
              print(calcnum1 - calcnum2)
          elif smoothOperator == "/":
              print(calcnum1 / calcnum2)
          elif smoothOperator == "*":
              print(calcnum1 * calcnum2)
          elif smoothOperator == "^":
              print(calcnum1 ** calcnum2)
          else:
              print(f"{smoothOperator} is not a valid operator")
    elif command == "whoami":
       print(user)
    elif command == "secret":
       print("congrats bro. you found a secret")
    elif command == "qeq":
       qeqa = float(input("enter value A: "))
       qeqb = float(input("enter value B: "))
       qeqc = float(input("enter value C: "))
       qeqf1 = ((qeqb * -1) + (((qeqb ** 2) - (4 * qeqa * qeqc)) ** 0.5)) / (2 * qeqa)
       qeqf2 = ((qeqb * -1) - (((qeqb ** 2) - (4 * qeqa * qeqc)) ** 0.5)) / (2 * qeqa)
       print(f"Solution 1 (+): {qeqf1}\nSolution 2 (-): {qeqf2}")
    elif command == "time":
        print(time)
    elif command == "pwd":
        print(wd)
    elif command == "ls":
        print(filesInDir)
    elif command == "cd":
        whereBro = input("which directory do you want to go buddy: ")
        if whereBro == "folder":
           wd = "folder"
        elif whereBro == "home":
           wd = "home"
        elif whereBro ==  totalDirs[2]:
            wd = totalDirs[2]
        else:
            print(f"either '{whereBro}' doesn't exist or is a file.")
    elif command == "infofetch":
        print("OS: starclanOS")
        print("Kernel: there is none")
        print("RAM: whatever you have in ur pc. device usage: (idk%)")
        print("Storage: you tell me bro")
        print(f"Time: {time}")
        print("Local IP: probably 192.168.something.something")
    elif command == "pcf":
        whatFileBro = input("contents of what file bro: ")
        if wd == "folder":
            if whatFileBro == "text file":
               print("hello i am text file")
            else:
               print(f"'{whatFileBro}' does not exist or is a directory")
        elif wd == totalDirs[2]:
            if whatFileBro == "test":
               print("this is an test meow")
    elif command == "mkdir":
        newDir = input("input the name of the folder you wanna make (it will appear in home only, sorry): ")
        totalDirs.append(newDir)
    else:
        print(f"'{command}' is not a valid command teehee")
