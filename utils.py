import string

def normalize(message):

    message = message.lower()

    message = message.strip()

    message = message.translate(
        str.maketrans(string.punctuation, " " * len(string.punctuation))
    )

    message = " ".join(message.split())

    return message