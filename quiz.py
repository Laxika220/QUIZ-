questions = ("How many elements in the periodic table?",
             "Where are the Himalayas located?",
             "What is the capital of Venezuela?",
             "What is China's currency?")

options = (("A.118", "B.90", "C.234", "D.117"),
           ("A.America", "B.India", "C.Australia", "D.Canada"),
           ("A.Caracas", "B.Equador", "C.New Delhi", "D.Ontario"),
           ("A.Yuan", "B.Dollar", "C.Rupees", "D.Dinar"))

answers = ("A", "B", "A", "A")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("--------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Choose the following (A, B, C, D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("CORRECT ")
    else:
        print("INCORRECT ")
        print(f"The correct answer was {answers[question_num]}")

    question_num += 1

print("--------------------")
print(f"Your final score is {score}/{len(questions)} ")
