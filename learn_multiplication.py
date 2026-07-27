import time
from colorama import Fore, Style
from random import randint
from groq import Groq

client = Groq(api_key="there your groq api")

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": "Top 5 multiplication tips for those who don't understand"}
    ]
)

def math_test(operation):
    if operation == "multiplication":
        a = randint(1, 10)
        b = randint(1, 10)
        answer = a * b
        symbol = "*"

    elif operation == "addition":
        a = randint(1, 10)
        b = randint(1, 10)
        answer = a + b
        symbol = "+"

    elif operation == "subtraction":
        a = randint(1, 10)
        b = randint(1, 10)

        if a < b:
            a, b = b, a

        answer = a - b
        symbol = "-"

    elif operation == "division":
        answer = randint(1, 10)
        b = randint(1, 10)
        a = answer * b
        symbol = "/"

    print(f"What is {a} {symbol} {b}?")

    user = int(input("Answer: "))

    if user == answer:
        print("True!")
    else:
        print(f"False! Correct answer: {answer}")
print(Fore.CYAN + "math test!")
while True:
    print(Style.RESET_ALL)
    user_choice = input(Fore.LIGHTCYAN_EX + "to start, type 'multiplication/addition/subtraction/division' (you can write 'tips' and it will give you the top 5 tips to learn multiplication): ").strip().lower()
    if user_choice == "tips":
        print(Fore.RED + response.choices[0].message.content)
    elif user_choice == "multiplication":
        math_test("multiplication")
    elif user_choice == "addition":
        math_test("addition")
    elif user_choice == "subtraction":
        math_test("subtraction")
    elif user_choice == "division":
        math_test("division")
        print(Style.RESET_ALL)
