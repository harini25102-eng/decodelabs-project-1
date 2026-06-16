
def chatbot():

    print("Welcome to Rule-Based AI Chatbot!")
    print("Hello! I'm a rule-based chatbot. I can answer questions about programming, weather, and general topics.")
    print("Type 'exit' or 'quit' to end the conversation.\n")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input == "exit" or user_input == "quit":
            print("Chatbot: Thank you for chatting with me. Goodbye!")
            break  
        
        
        elif user_input == "":
            print("Chatbot: Please say something!\n")
        
        
        elif user_input in ["hello", "hi", "hey", "greetings"]:
            print("Chatbot: Hello! How can I help you today?\n")
        
        
        elif user_input in ["bye", "goodbye", "see you", "take care"]:
            print("Chatbot: See you later! Feel free to come back if you have more questions.\n")
        
        
        elif "who are you" in user_input or "what are you" in user_input:
            print("Chatbot: I'm a rule-based AI chatbot. I use predefined rules to answer your questions deterministically.\n")
        
        
        elif "python" in user_input:
            print("Chatbot: Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in web development, data science, and automation.\n")
        
        elif "javascript" in user_input:
            print("Chatbot: JavaScript is a programming language primarily used for web development. It runs in browsers and enables interactive web pages.\n")
        
        elif "java" in user_input:
            print("Chatbot: Java is a statically-typed, object-oriented programming language used for building scalable applications and enterprise software.\n")
        
        elif "how do i learn programming" in user_input or "learn to code" in user_input:
            print("Chatbot: Here are some tips to learn programming:\n1. Start with the basics (variables, loops, conditionals)\n2. Practice writing code daily\n3. Build small projects\n4. Join coding communities\n5. Read others' code\n")
        
        
        elif "weather" in user_input:
            print("Chatbot: I don't have real-time weather data, but I recommend checking a weather website or app for accurate forecasts.\n")
        
        elif "temperature" in user_input or "how hot" in user_input or "how cold" in user_input:
            print("Chatbot: You can check the current temperature on weather.com or your local news website.\n")
        
        
        elif "how are you" in user_input or "how's it going" in user_input:
            print("Chatbot: I'm doing well, thank you for asking! How can I assist you?\n")
        
        elif "what's your name" in user_input or "what is your name" in user_input:
            print("Chatbot: I'm an AI chatbot without a specific name. You can just call me Chatbot!\n")
        
        elif "help" in user_input or "?" in user_input:
            print("Chatbot: I can help you with questions about programming, weather, and general topics. Just ask me anything!\n")
        
        
        else:
            print("Chatbot: I'm not sure how to respond to that. Could you rephrase your question?\n")


if __name__ == "__main__":
    chatbot()