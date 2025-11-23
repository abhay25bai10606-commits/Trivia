import tkinter as tk
import random

questions = {
    "100": '8',
    "200": '2'
}

all_questions = list(questions.keys())
total_number = len(all_questions)   
selected_questions = random.sample(all_questions, total_number)

idx = 0
score = 0

question = selected_questions[idx]
correct = questions[question]

root = tk.Tk()
root.title("question")
root.geometry("320x260")

q_label = tk.Label(root, text=f"{idx+1}.{question}", font=("Arial", 16))
q_label.pack(pady=10)

answer_entry = tk.Entry(root, font=("Arial", 14))
answer_entry.pack()

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

score_label = tk.Label(root, text=f"Score: {score}", font=("Arial", 14))
score_label.pack(pady=5)

def submit_answer():
    global score
    ans = answer_entry.get().lower().split()

    if ans == correct.lower().split():   
        result_label.config(text="correct\n", fg="green")
        score += 1
        score_label.config(text=f"Score: {score}")
    else:
        result_label.config(text=f"wrong :{correct}.\n", fg="red")

def next_question():
    global idx, question, correct

    idx += 1
    if idx >= len(selected_questions):
        q_label.config(text="Quiz Finished!")
        answer_entry.delete(0, tk.END)
        answer_entry.config(state="disabled")
        result_label.config(text=f"Final Score: {score}", fg="blue")
        return

    question = selected_questions[idx]
    correct = questions[question]

    q_label.config(text=f"{idx+1}.{question}")
    answer_entry.delete(0, tk.END)
    result_label.config(text="")

submit_btn = tk.Button(root, text="Submit", font=("Arial", 14), command=submit_answer)
submit_btn.pack()

next_btn = tk.Button(root, text="Next Question", font=("Arial", 14), command=next_question)
next_btn.pack(pady=5)

root.mainloop()
