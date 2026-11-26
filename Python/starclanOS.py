print("welcome to starclanOS blud")
user = input("Enter a username: ")
password = input("Enter a password: ")
while True:
   login = input(f"Welcome, {user}! pls log in again, put ur password >>> ")
   if login == password:
       print("congrats mate welcome")
       break
   else:
       print("WRONG PASSWORD HAHA")
while True:
    command = input("type a command. type help to see commands lol: ")
    if command == "help":
        print("~ list of commands ~\nhelp: displays this\nexit: exits\necho: says what you say\ncalculator: enters a calc\nwhoami: says who you are")
    if command == "exit":
        print("Bye-bye!")
        break
    if command == "echo":
        echoinput = input("type something and i will repeat: ")
        print(echoinput)
    if command == "calculator":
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
          if smoothOperator == "-":
              print(calcnum1 - calcnum2)
          if smoothOperator == "/":
              print(calcnum1 / calcnum2)
          if smoothOperator == "*":
              print(calcnum1 * calcnum2)
    if command == "whoami":
       print(user)
