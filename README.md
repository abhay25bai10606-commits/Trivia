# **README.md**

## Trivia Quiz Game (Tkinter)

A simple Python-based **Trivia Quiz Game** built using **Tkinter**.
The game displays a question, takes user input, checks the answer, updates score, and moves to the next question until all questions are completed.

##  **Features**

* GUI created using **Tkinter**
* Random question selection
* Input box for answers
* Instant correct/wrong feedback
* Score tracking
* Final score display after quiz ends
* Simple and lightweight code structure

##  **Technologies Used**

* **Python 3**
* **Tkinter** (built-in GUI library)
* **Random** module

## **Project Structure**

##  **How to Run the Game**

1. Make sure Python 3 is installed.
2. Save the script as `TRIVIA.py`.
3. Run the program:

python TRIVIA.py

The GUI window will open automatically.

##  **How the Game Works**

* The game loads predefined questions stored in a dictionary:

python
questions = {
    "100": "8",
    "200": "2"
}

* Questions are shuffled randomly.
* User enters an answer in the input box.
* On clicking **Submit**, the app:

  * Compares it with the correct answer
  * Updates the score
  * Shows "correct" or "wrong"
* On clicking **Next Question**, the next question is displayed.
* After all questions are answered, the final score is displayed.

## **Code Overview**

### Main Components:

* Tkinter window setup
* Labels for question, result, and score
* Input Entry box
* Submit and Next buttons
* Validation logic
* Final score message

## **Future Enhancements**

* Add more questions
* Add multiple-choice options (MCQs)
* Add timer
* Add categories or difficulty levels
* Store scores in a file

## **Author**

Made by **Abhay Singh Chauhan**

