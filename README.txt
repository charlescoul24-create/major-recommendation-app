MAJOR RECOMMENDATION ENGINE - DELIVERABLE 3 (FINAL APP + BONUS)
===============================================================

Project Folder Layout
---------------------
  data/
    choices.txt                   - 25 Morgan State majors, descriptions, and 25-score rows
    question.txt                  - 25 numbered quiz questions
  choice_loader.py                - Loads major names and descriptions from data/choices.txt
  score_loader.py                 - Loads questions and validates 1-5 scores per major
  question.py                     - Role 1: Question class
  choice.py                       - Role 1: Choice class (score & match_percent methods)
  assessment.py                   - Role 1: Assessment class (top_matches) & load_assessment()
  quiz_screen.py                  - Role 2: Modern Tkinter quiz window (1 question at a time, 1-5 cards, progress bar)
  results_screen.py               - Role 3: Top-3 match cards, visual percentage bars, and Save Report bar
  HOW_TO_UPDATE.txt               - Role 3: Plain-language admin guide for non-coders
  main.py                         - Role 4: Main launcher window, live reloading, and file-error handling
  report.py                       - Bonus: Builds & saves timestamped reports without overwriting old files
  TEST_RESULTS_AND_VIVA_GUIDE.txt - Turn-in test notes (Persona, Edit, Broken File) + 5-min verbal explanation prep


How to Run
----------
1. Requires Python 3 only (uses built-in standard library + Tkinter; zero third-party packages).
2. Run from terminal / Command Prompt:
     python main.py
   (Or open main.py in IDLE and press F5.)
