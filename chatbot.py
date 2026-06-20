print("===================================")
print("      SIMPLE CHATBOT PROJECT")
print("===================================")
print("Type 'bye' to exit")

while True:
    user = input("You: ").strip().lower()

    if "hello" in user or "hi" in user:
        print("Bot: Hello! How can I help you?")

    elif "how are you" in user:
        print("Bot: I am fine. Thank you!")

    elif "your name" in user or "name" in user:
        print("Bot: My name is ChatBot.")

    elif "who created you" in user:
        print("Bot: I was created by Likhitha.")

    elif "purpose" in user:
        print("Bot: My purpose is to answer simple questions.")

    elif "vlsi" in user:
        print("Bot: VLSI stands for Very Large Scale Integration.")

    elif "fpga" in user:
        print("Bot: FPGA is a programmable hardware device.")

    elif "python" in user:
        print("Bot: Python is a popular programming language.")

    elif "ece" in user:
        print("Bot: ECE stands for Electronics and Communication Engineering.")

    elif "college" in user:
        print("Bot: I can answer questions related to college topics.")

    elif "thank" in user:
        print("Bot: You are welcome!")

    elif "good morning" in user:
        print("Bot: Good morning! Have a great day.")

    elif "good afternoon" in user:
        print("Bot: Good afternoon!")

    elif "good evening" in user:
        print("Bot: Good evening!")

    elif "bye" == user:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that question.")