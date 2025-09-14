import requests
import random
import html
import threading
import time

TIME_LIMIT = 30  


timeout_flag = False

def fetch_trivia_questions(amount=5, category=None):
    url = "https://opentdb.com/api.php"
    params = {
        "amount": amount,
        "type": "multiple"
    }
    if category:
        params["category"] = category
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0:
            return data["results"]
    print(" Failed to fetch trivia questions.")
    return []

def start_timer():
    global timeout_flag
    timeout_flag = False
    def countdown():
        global timeout_flag
        time.sleep(TIME_LIMIT)
        timeout_flag = True
    thread = threading.Thread(target=countdown)
    thread.daemon = True
    thread.start()

def ask_question(q_data, q_num):
    global timeout_flag
    question = html.unescape(q_data["question"])
    correct = html.unescape(q_data["correct_answer"])
    incorrect = [html.unescape(ans) for ans in q_data["incorrect_answers"]]
    options = incorrect + [correct]
    random.shuffle(options)

    print(f"\n Question {q_num}: {question}")
    print(f" Category: {q_data['category']}")
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt}")

    start_timer()
    answer = None
    start_time = time.time()

    while True:
        try:
            answer = input(f"\n Your answer (1-{len(options)}): ").strip()
            if timeout_flag:
                print(" Time's up!")
                return False
            if not answer.isdigit() or not (1 <= int(answer) <= len(options)):
                print(" Invalid input. Please enter a number between 1 and 4.")
                continue
            break
        except Exception:
            print(" Error reading input.")
            return False

    elapsed = time.time() - start_time
    selected = options[int(answer) - 1]
    if selected == correct:
        print(f" Correct! ({round(elapsed, 1)}s)")
        return True
    else:
        print(f" Incorrect. Correct answer: {correct}")
        return False

def main():
    print(" Welcome to the Trivia Quiz!")
    print("You'll get 5 multiple-choice questions.\n")

    questions = fetch_trivia_questions(amount=5)
    if not questions:
        return

    score = 0
    for i, q in enumerate(questions, 1):
        if ask_question(q, i):
            score += 1

    print("\n Quiz Complete!")
    print(f" Your final score: {score} out of {len(questions)}")

if __name__ == "__main__":
    main()
