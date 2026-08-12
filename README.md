# Timetable Bot 📚

A Python-based college timetable chatbot designed to help students quickly access their daily class information through simple natural-language-like commands.

The bot uses a **rule-based intent detection system** to understand user messages and provide the required timetable information.

---

## 🎯 Purpose

The main purpose of this project is to make checking a college timetable faster and easier.

Instead of manually opening a timetable and searching for a particular class, a student can simply ask questions such as:

- "What's today's schedule?"
- "First class"
- "Next class"
- "Previous class"
- "How many classes are left?"
- "Classes before lunch"
- "Classes after lunch"
- "What is the 3rd class?"

The bot identifies the user's intention and returns the relevant information from the timetable.

---

## ✨ Features

### 📅 Schedule Information

- View today's complete class schedule
- View the current class
- Find the next class
- Find the previous class
- Find the first class
- Find the last class
- View remaining classes for the day
- View classes before lunch
- View classes after lunch
- Find a class by its number

### 🏫 Class Information

The timetable stores additional information about subjects, including:

- Subject name
- Full subject name
- Teacher
- Room number
- Class type (Theory / Lab / Activity)

Class responses can also display the room number along with the subject and timing.

### 💬 User Input Handling

The bot can handle different variations of the same request.

For example:

```text
Second class
second-class
SECOND CLASS!!! 
```

### 🛠️ Technologies Used

- Python
- Python dictionaries
- Python functions
- datetime module
- string module
- Rule-based keyword matching
- String normalization
- Git
- GitHub 
