def chatbot_response(user_input):
    user_input = user_input.lower()

    if "admission" in user_input:
        return "Admissions are open from June to August. Visit the admission office for details."

    elif "exam" in user_input:
        return "The exam timetable is available on the college website."

    elif "library" in user_input:
        return "The library is open from 8 AM to 8 PM on weekdays."

    elif "hostel" in user_input:
        return "Hostel facilities are available for both boys and girls."

    elif "fee" in user_input:
        return "You can pay fees online through the student portal."

    elif "placement" in user_input:
        return "The placement cell organizes recruitment drives every semester."

    else:
        return "Sorry, I don't understand that query. Please contact the helpdesk."

print("=== College Helpdesk Chatbot ===")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Chatbot: Thank you for using the College Helpdesk Chatbot!")
        break

    response = chatbot_response(user)
    print("Chatbot:", response)
