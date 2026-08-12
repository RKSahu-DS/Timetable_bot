from datetime import datetime
from commands import commands
from utils import normalize
from timetable import timetable
from subject import subjects


def today():
    current_day = datetime.now().strftime("%A")
    return current_day
def today_schedule():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]
    
    if not schedule:
        return f"📅 {current_day}'s Schedule\n\nNo classes today."
    
    response = f"📅 {current_day}'s Schedule\n\n"

    for class_info in schedule:

        subject = class_info["subject"]
        start = class_info["start"]
        end = class_info["end"]

        response += f"{start} - {end} → {subject}\n"

    return response
def current_class():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    current_time = datetime.now().strftime("%H:%M")
    current_time = datetime.strptime(current_time, "%H:%M").time()

    for class_info in schedule:

        start = datetime.strptime(class_info["start"], "%H:%M").time()
        end = datetime.strptime(class_info["end"], "%H:%M").time()

        if start <= current_time < end:
            return class_info

    return None
def next_class():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    current_time = datetime.now().strftime("%H:%M")
    current_time = datetime.strptime(current_time, "%H:%M").time()

    for class_info in schedule:

        start = datetime.strptime(class_info["start"], "%H:%M").time()

        if start > current_time:
            return class_info

    return None
def previous_class():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    current_time = datetime.now().strftime("%H:%M")
    current_time = datetime.strptime(current_time, "%H:%M").time()

    previous = None

    for class_info in schedule:

        end = datetime.strptime(class_info["end"], "%H:%M").time()

        if end <= current_time:
            previous = class_info

    return previous
def first_class():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    if not schedule:
        return None

    return schedule[0]
def last_class():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    if not schedule:
        return None

    return schedule[-1]

def current_time():
    return datetime.now().strftime("%I:%M %p")

def current_day():
    return datetime.now().strftime("%A")

def remaining_classes():

    current_day = datetime.now().strftime("%A")

    schedule = timetable[current_day]

    current_time = datetime.now().strftime("%H:%M")
    current_time = datetime.strptime(current_time, "%H:%M").time()

    remaining = []

    for class_info in schedule:

        start = datetime.strptime(class_info["start"], "%H:%M").time()

        if class_info["subject"] != "Lunch" and start > current_time:
            remaining.append(class_info)

    return remaining

def lunch():
    current_day = datetime.now().strftime("%A")
    schedule = timetable[current_day]

    for class_info in schedule:
        if class_info["subject"].lower() == "lunch":
            return class_info

    return None

def before_lunch():
    current_day = datetime.now().strftime("%A")
    schedule = timetable[current_day]

    for i, class_info in enumerate(schedule):

        if class_info["subject"].lower() == "lunch":

            if i == 0:
                return None

            return schedule[i - 1]

    return None

def after_lunch():
    current_day = datetime.now().strftime("%A")
    schedule = timetable[current_day]

    for i, class_info in enumerate(schedule):

        if class_info["subject"].lower() == "lunch":

            if i + 1 >= len(schedule):
                return None

            return schedule[i + 1]

    return None

def format_class(class_info, title):

    if class_info is None:
        return f"There is no {title.lower()} available right now."

    subject = class_info["subject"]
    start = class_info["start"]
    end = class_info["end"]
    room = subjects[subject]["room"]

    return f"📚 {title}\n\n{subject}\n{start} - {end}\n🏫 Room: {room}"

def format_classes(classes, title):

    if not classes:
        return f"There are no {title.lower()} available right now."

    response = f"📚 {title}\n\n"

    for class_info in classes:

        subject = class_info["subject"]
        start = class_info["start"]
        end = class_info["end"]
        room = subjects[subject]["room"]

        response += f"{start} - {end} → {subject} | 🏫 {room}\n"

    return response

def detect_intent(message):

    message = normalize(message)

    best_intent = None
    best_keyword_length = 0

    for intent, keywords in commands.items():

        for keyword in keywords:

            if keyword in message and len(keyword) > best_keyword_length:
                best_intent = intent
                best_keyword_length = len(keyword)

    return best_intent

def class_by_number(number):

    current_day = datetime.now().strftime("%A")
    schedule = timetable[current_day]
 
    classes = []

    for class_info in schedule:
        if class_info["subject"] != "Lunch":
            classes.append(class_info)

    if number <= len(classes):
        return classes[number - 1]

    return None

def get_reply(message):

    message = normalize(message)

    if not message.strip():
        return "Please enter something."

    intent = detect_intent(message)

    if intent == "today_schedule":
        return today_schedule()

    elif intent == "current_class":
        return format_class(current_class(), "Current Class")

    elif intent == "next_class":
        return format_class(next_class(), "Next Class")
    
    elif intent == "previous_class":
        return format_class(previous_class(), "Previous Class")

    elif intent == "first_class":
        return format_class(first_class(), "First Class")

    elif intent == "last_class":
        return format_class(last_class(), "Last Class")

    elif intent == "lunch":
        return format_class(lunch(), "Lunch")

    elif intent == "before_lunch":
        return format_class(before_lunch(), "Before Lunch")

    elif intent == "after_lunch":
        return format_class(after_lunch(), "After Lunch")

    elif intent == "remaining_classes":
        return format_classes(remaining_classes(), "Remaining Classes")

    elif intent == "current_time":
        return current_time()

    elif intent == "current_day":
        return current_day()
    
    elif intent == "previous_class":
        return format_class(previous_class(), "Previous Class")
    
    elif intent == "first_class":
        return format_class(first_class(), "First Class")
    
    elif intent == "lunch":
        return format_class(lunch(), "Lunch")
    
    elif intent == "class_by_number":

        if "second" in message or "2nd" in message or "dusri" in message or "dusra" in message:
            number = 2

        elif "third" in message or "3rd" in message or "teesri" in message or "teesra" in message:
            number = 3

        elif "fourth" in message or "4th" in message or "chauthi" in message or "chautha" in message:
            number = 4

        elif "fifth" in message or "5th" in message or "paanchvi" in message or "pachvi" in message or "paanchva" in message or "pachva" in message:
            number = 5

        elif "sixth" in message or "6th" in message or "chhathi" in message or "chhatha" in message:
            number = 6

        elif "seventh" in message or "7th" in message or "saatvi" in message or "saatva" in message:
            number = 7

        else:
            return "I couldn't understand which class number you mean."

        return format_class(class_by_number(number), f"Class {number}")
    
    elif intent == "remaining_classes":
        return format_classes(remaining_classes(), "Remaining Classes")

    elif intent == "college_over":
        return format_class(last_class(), "College Ends")

    elif intent == "current_time":
        return current_time()

    elif intent == "current_day":
        return current_day()

    elif intent == "general_talk":
        return "Hey bro! 👋 How can I help you with your timetable?"

    elif intent == "help":
        return """I can help you with:

        • Today's schedule
        • Current class
        • Next class
        • Previous class
        • First / last class
        • 2nd, 3rd, 4th... class
        • Lunch
        • Before / after lunch
        • Remaining classes
        • College ending time
        • Current time / day
        """
    
    return "Sorry, I didn't understand."