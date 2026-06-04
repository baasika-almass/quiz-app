import random
import time


# ─── Question Bank ───────────────────────────────────────────────────────────

QUESTIONS = {
    "Python": [
        {
            "question": "What does len() do in Python?",
            "options": ["A. Returns the length of an object", "B. Converts to list", "C. Prints output", "D. Checks type"],
            "answer": "A",
            "explanation": "len() returns the number of items in an object like a list or string."
        },
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["A. function", "B. def", "C. define", "D. func"],
            "answer": "B",
            "explanation": "def is the keyword used to define functions in Python."
        },
        {
            "question": "What is the output of type(3.14)?",
            "options": ["A. int", "B. str", "C. float", "D. double"],
            "answer": "C",
            "explanation": "3.14 is a floating point number, so type() returns float."
        },
        {
            "question": "Which of these is a Python dictionary?",
            "options": ["A. [1,2,3]", "B. (1,2,3)", "C. {1,2,3}", "D. {'a':1}"],
            "answer": "D",
            "explanation": "Dictionaries use curly braces with key:value pairs like {'a':1}."
        },
        {
            "question": "What does the append() method do to a list?",
            "options": ["A. Removes last item", "B. Adds item to end", "C. Sorts the list", "D. Reverses the list"],
            "answer": "B",
            "explanation": "append() adds a new item to the end of a list."
        },
    ],

    "ML Basics": [
        {
            "question": "What does ML stand for?",
            "options": ["A. Machine Logic", "B. Machine Learning", "C. Model Logic", "D. Meta Learning"],
            "answer": "B",
            "explanation": "ML stands for Machine Learning — teaching machines to learn from data."
        },
        {
            "question": "Which library is most used for ML in Python?",
            "options": ["A. NumPy", "B. Pandas", "C. Scikit-learn", "D. Matplotlib"],
            "answer": "C",
            "explanation": "Scikit-learn is the most popular ML library for classical ML algorithms."
        },
        {
            "question": "What is overfitting?",
            "options": ["A. Model too simple", "B. Model performs well on all data", "C. Model memorizes training data", "D. Model has no errors"],
            "answer": "C",
            "explanation": "Overfitting is when a model memorizes training data but fails on new data."
        },
        {
            "question": "What is a training dataset used for?",
            "options": ["A. Testing the model", "B. Teaching the model", "C. Validating results", "D. Deploying the model"],
            "answer": "B",
            "explanation": "Training data is used to teach the ML model patterns and relationships."
        },
        {
            "question": "Which is an example of supervised learning?",
            "options": ["A. Clustering", "B. Spam detection", "C. Data compression", "D. Anomaly detection"],
            "answer": "B",
            "explanation": "Spam detection uses labeled data (spam/not spam) — that is supervised learning."
        },
    ],

    "General Knowledge": [
        {
            "question": "What is the capital of France?",
            "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
            "answer": "C",
            "explanation": "Paris is the capital and largest city of France."
        },
        {
            "question": "How many planets are in our solar system?",
            "options": ["A. 7", "B. 8", "C. 9", "D. 10"],
            "answer": "B",
            "explanation": "There are 8 planets: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune."
        },
        {
            "question": "Who invented the telephone?",
            "options": ["A. Thomas Edison", "B. Nikola Tesla", "C. Alexander Graham Bell", "D. Albert Einstein"],
            "answer": "C",
            "explanation": "Alexander Graham Bell is credited with inventing the telephone in 1876."
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
            "answer": "D",
            "explanation": "The Pacific Ocean is the largest and deepest ocean on Earth."
        },
        {
            "question": "Which country has the largest population?",
            "options": ["A. USA", "B. India", "C. China", "D. Russia"],
            "answer": "B",
            "explanation": "India surpassed China in 2023 to become the most populous country."
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["A. WA", "B. HO", "C. H2O", "D. OW"],
            "answer": "C",
            "explanation": "Water is made of 2 Hydrogen atoms and 1 Oxygen atom — H2O."
        },
        {
            "question": "How many continents are there on Earth?",
            "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
            "answer": "C",
            "explanation": "There are 7 continents: Africa, Antarctica, Asia, Australia, Europe, North America, South America."
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["A. Vincent van Gogh", "B. Pablo Picasso", "C. Michelangelo", "D. Leonardo da Vinci"],
            "answer": "D",
            "explanation": "The Mona Lisa was painted by Leonardo da Vinci in the early 16th century."
        },
        {
            "question": "What is the fastest animal on land?",
            "options": ["A. Lion", "B. Cheetah", "C. Horse", "D. Leopard"],
            "answer": "B",
            "explanation": "The cheetah is the fastest land animal, reaching speeds up to 120 km/h."
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A. Venus", "B. Jupiter", "C. Mars", "D. Saturn"],
            "answer": "C",
            "explanation": "Mars is called the Red Planet because of its reddish appearance caused by iron oxide."
        },
    ],

    "General Tech": [
        {
            "question": "What does CPU stand for?",
            "options": ["A. Central Processing Unit", "B. Core Power Unit", "C. Computer Processing Unit", "D. Central Program Unit"],
            "answer": "A",
            "explanation": "CPU stands for Central Processing Unit — the brain of a computer."
        },
        {
            "question": "What is GitHub used for?",
            "options": ["A. Video editing", "B. Version control and code hosting", "C. Running ML models", "D. Designing websites"],
            "answer": "B",
            "explanation": "GitHub is a platform for version control and hosting code using Git."
        },
        {
            "question": "What does API stand for?",
            "options": ["A. Application Programming Interface", "B. Automated Program Input", "C. Application Process Integration", "D. Advanced Protocol Interface"],
            "answer": "A",
            "explanation": "API stands for Application Programming Interface — a way for apps to communicate."
        },
        {
            "question": "Which language is primarily used for web styling?",
            "options": ["A. Python", "B. JavaScript", "C. CSS", "D. SQL"],
            "answer": "C",
            "explanation": "CSS (Cascading Style Sheets) is used to style and design web pages."
        },
        {
            "question": "What does RAM stand for?",
            "options": ["A. Read Access Memory", "B. Random Access Memory", "C. Run Application Memory", "D. Rapid Access Module"],
            "answer": "B",
            "explanation": "RAM stands for Random Access Memory — temporary fast storage used by programs."
        },
    ],
}


# ─── Helper Functions ─────────────────────────────────────────────────────────

def show_menu():
    """Show the category selection menu."""
    print("\n  🎯 QUIZ APP")
    print("  " + "=" * 30)
    print("  Choose a category:\n")
    categories = list(QUESTIONS.keys())
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat} ({len(QUESTIONS[cat])} questions)")
    print(f"  {len(categories) + 1}. Exit")
    return categories


def get_category(categories):
    """Get valid category choice from user."""
    while True:
        try:
            choice = int(input(f"\n  Enter choice (1-{len(categories) + 1}): "))
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            elif choice == len(categories) + 1:
                return None
            else:
                print("  Invalid choice. Try again.")
        except ValueError:
            print("  Please enter a number.")


def ask_question(q_num, total, question_data):
    """Ask a single question and return True if correct."""
    print(f"\n  Question {q_num} of {total}")
    print("  " + "-" * 30)
    print(f"  {question_data['question']}\n")

    for option in question_data["options"]:
        print(f"  {option}")

    while True:
        answer = input("\n  Your answer (A/B/C/D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("  Please enter A, B, C, or D.")

    correct = answer == question_data["answer"]

    if correct:
        print("  ✓ Correct!")
    else:
        print(f"  ✗ Wrong! The answer was {question_data['answer']}.")

    print(f"  💡 {question_data['explanation']}")
    return correct


def show_result(score, total, category):
    """Display the final result."""
    percentage = round((score / total) * 100)
    print("\n  " + "=" * 30)
    print(f"  QUIZ COMPLETE — {category}")
    print("  " + "=" * 30)
    print(f"  Score     : {score}/{total}")
    print(f"  Percentage: {percentage}%")

    if percentage == 100:
        print("  Result    : Perfect score! 🏆")
    elif percentage >= 80:
        print("  Result    : Excellent! 🎉")
    elif percentage >= 60:
        print("  Result    : Good job! 👍")
    elif percentage >= 40:
        print("  Result    : Keep practising! 📚")
    else:
        print("  Result    : Don't give up! 💪")
    print("  " + "=" * 30)


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("\n  Welcome to the Quiz App!")

    while True:
        categories = show_menu()
        category = get_category(categories)

        if category is None:
            print("\n  Thanks for playing! Keep learning! 🚀\n")
            break

        questions = QUESTIONS[category].copy()
        random.shuffle(questions)

        score = 0
        for i, q in enumerate(questions, 1):
            correct = ask_question(i, len(questions), q)
            if correct:
                score += 1
            time.sleep(0.5)

        show_result(score, len(questions), category)

        again = input("\n  Play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("\n  Thanks for playing! Keep learning! 🚀\n")
            break


if __name__ == "__main__":
    main()