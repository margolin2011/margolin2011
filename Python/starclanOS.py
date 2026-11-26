from datetime import datetime
time = datetime.now()
print("welcome to starclanOS blud")
user = input("Enter a username: ")
while True:
    command = input("type a command. type help to see commands lol: ")
    if command == "help":
        print("~ list of commands ~\nhelp: displays this\nexit: exits\necho: says what you say\ncalculator: enters a calc\nwhoami: says who you are\nqeq: stands for quadratic equation. does quadratic equation stuff\ntime: displays the time")
    elif command == "exit":
        print("Bye-bye!")
        break
    elif command == "echo":
        echoinput = input("type something and i will repeat: ")
        print(echoinput)
    elif command == "calculator":
        while True:
       # oh boy here we go :(
          smoothOperator = input("input an operator or press q to quit: + - / *: ")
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
    else:
        print(f"'{command}' is not a valid command teehee")
