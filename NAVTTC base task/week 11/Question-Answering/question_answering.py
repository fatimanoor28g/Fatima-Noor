knowledge_base = {
    "annual leave": "Employees receive 20 annual leave days.",
    "working hours": "Working hours are 9 AM to 6 PM.",
    "remote work": "Remote work requires manager approval.",
    "office days": "The office operates Monday to Friday."
}


def answer_question(question):

    question = question.lower()

    for keyword, answer in knowledge_base.items():

        if keyword in question:
            return answer

    return "Sorry, I could not find an answer."


questions = [
    "How many annual leave days?",
    "What are the working hours?",
    "Tell me about remote work.",
    "Which office days are there?",
    "What is the company salary?"
]

for question in questions:

    print("\nQuestion:", question)
    print("Answer:", answer_question(question))