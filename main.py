from quiz import load_questions, check_answer, calculate_score

def start_quiz():
    print("\n===================================")
    print("        WELCOME TO QUIZ GAME       ")
    print("===================================\n")

    questions = load_questions()
    score = 0

    for index, q in enumerate(questions, start=1):
        print(f"\nQ{index}: {q['question']}\n")

        options = q['options']
        for i, option in enumerate(options, start=1):
            print(f"{i}. {option}")

        try:
            user_choice = int(input("\nEnter your answer (1-4): "))
        except ValueError:
            print("Invalid input. Skipping question.")
            continue

        if check_answer(q, user_choice):
            print("✔ Correct Answer!")
            score += 1
        else:
            print(f"✘ Wrong Answer! Correct answer: {q['answer']}")

    final_score = calculate_score(score, len(questions))

    print("\n===================================") #show results
    print("            RESULT                 ")
    print("===================================")
    print(f"Total Questions: {len(questions)}")
    print(f"Correct Answers: {score}")
    print(f"Final Score: {final_score}%")
    print("===================================\n")


if __name__ == "__main__":
    start_quiz()