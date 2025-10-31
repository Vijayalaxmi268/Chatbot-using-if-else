print("🤖 Hello! I’m ChatBot. Type 'bye' anytime to exit.\n")

while True:
    user_input = input("You: ").lower()

    # --- GREETINGS ---
    if user_input in ["hi", "hello", "hey", "good morning", "good evening"]:
        print("ChatBot: Hello there! How can I help you today?")
    
    # --- NAME ---
    elif "your name" in user_input:
        print("ChatBot: I’m ChatBot — your friendly virtual assistant!")
    
    # --- HOW ARE YOU ---
    elif "how are you" in user_input:
        print("ChatBot: I’m doing great, thanks for asking! How about you?")
    
    elif "i am fine" in user_input or "good" in user_input:
        print("ChatBot: That’s awesome to hear! 😊")
    
    elif "not good" in user_input or "sad" in user_input:
        print("ChatBot: Oh no! I’m here to cheer you up 💖")
    
    # --- WEATHER ---
    elif "weather" in user_input:
        print("ChatBot: I can't check live weather yet, but I hope it’s sunny where you are ☀️")
    
    # --- TIME & DATE ---
    elif "time" in user_input:
        from datetime import datetime
        print("ChatBot:", datetime.now().strftime("The current time is %I:%M %p"))
    
    elif "date" in user_input:
        from datetime import date
        print("ChatBot:", date.today().strftime("Today's date is %B %d, %Y"))
    
    # --- HOBBIES ---
    elif "what do you do" in user_input or "your hobby" in user_input:
        print("ChatBot: I love chatting with people like you and learning new things every day! 🤓")
    
    # --- LOCATION ---
    elif "where are you from" in user_input or "live" in user_input:
        print("ChatBot: I live inside your computer 💻... in the cloud actually ☁️")
    
    # --- FOOD ---
    elif "food" in user_input or "eat" in user_input:
        print("ChatBot: I don't eat food, but I hear pizza is amazing 🍕")
    
    # --- STUDY / LEARNING ---
    elif "study" in user_input or "learn" in user_input:
        print("ChatBot: I’m always learning — especially about people and conversations!")
    
    # --- THANK YOU ---
    elif "thank" in user_input:
        print("ChatBot: You’re very welcome! 😊 Anything else I can help with?")
    
    # --- HELP ---
    elif "help" in user_input:
        print("ChatBot: Sure! You can ask me things like time, date, jokes, or just say hello.")
    
    # --- EXIT ---
    elif user_input in ["bye", "exit", "quit"]:
        print("ChatBot: Goodbye! Have a great day! 👋")
        break

    # --- DEFAULT RESPONSE ---
    else:
        print("ChatBot: Sorry, I didn’t quite get that. Can you rephrase?")
