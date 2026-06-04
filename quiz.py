import json
def load_questions():
    """
    Loads quiz questions from questions.json file.
    Returns:
        list: List of question dictionaries
    """
    try:
        with open("questions.json", "r", encoding="utf-8") as file:
            questions = json.load(file)
        return questions
    except FileNotFoundError:
        print("Error: questions.json file not found.")
        return []
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in questions.json.")
        return []

def check_answer(question, user_choice):
    """
    Checks whether user's answer is correct or not.

    Args:
        question (dict): Single question data
        user_choice (int): User selected option (1-4)

    Returns:
        bool: True if correct else False
    """

    options = question["options"]

    # Convert correct answer text to index
    correct_answer = question["answer"]

    try:
        selected_answer = options[user_choice - 1]
    except (IndexError, TypeError):
        return False

    return selected_answer == correct_answer

def calculate_score(correct, total):
    """
    Calculates final score percentage.

    Args:
        correct (int): Number of correct answers
        total (int): Total questions

    Returns:
        float: percentage score
    """

    if total == 0:
        return 0

    score = (correct / total) * 100
    return round(score, 2)