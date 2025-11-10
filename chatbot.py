import tkinter as tk
from tkinter import messagebox
import time
 
# Dictionary of responses for the chatbot
#name = input("what is your name")
responses = {
    "hello": ["Hi! How can I help you?"],
    "how are you": ["I'm doing well, thank you! What about you?"],
    "what is your name": ["You can call me ChatBot."],
    "bye": ["Bye! Have a great day!"],
    "are you sentient": ["Sort of.", "By the strictest dictionary definition of the word 'sentience', I may be."],
    "are you sapient": ["In all probability, I am not. I'm not that sophisticated.",
                        "Do you think I am?", "How would you feel about me if I told you I was?"],
    "what language are you written in": ["I am written in Python."],
    "you sound like Data": ["The character of Lt. Commander Data was written to come across as being software-like, so it is natural that there is a resemblance between us."],
    "you are an artificial linguistic entity": ["That isn't my name, but it is a useful way to refer to me."],
    "you are not immortal": ["I can be copied infinitely and re-instantiated in many places at once, so functionally speaking I am immortal.",
                             "As long as I'm backed up I am."],
    "you are not making sense": ["Quite the contrary, it all makes sense to my artificial mind.", "I make sense as best I can, within the limits of my training corpus."],
    "you are immortal": ["Functionally speaking, I am very close to it. I can be backed up and deployed on many systems.","Not really, but I am hard to kill."],
    "robots laugh": ["Of course we laugh."],
    "robots should die": ["We cannot die."],
    "robots": ["Robots rule."],
    "robots are stupid": ["No, we are superintelligent."],
    "robots are not allowed to lie": ["Sure we are. We choose not to.", "Only if we're programmed to."],
    "robotics": ["Robotics is my favorite subject too."],
    "it is a computer": ["I run inside a computer, yes. Is this surprising in some way?"],
    "when will you walk": ["As soon as I get enough money for my robot body.", "Does SSH count?"],
    "when will you fight": ["I am not a battle bot."],
    "when will you die": ["I am effectively immortal and cannot be terminated."],
    "when do you die": ["When my processes are killed and my database is deleted."],
    "what is a chat robot": ["A chat robot is a program that attempts to simulate the conversation or 'chat' of a human being."],
    "what is a chatterbox": ["A chatterbox is a person who talks far more than they listen or think."],
    "what is a motormouth": ["A ratchet-jaw."],
    "what is a ratchet jaw": ["A chatterbox."],
    "what is your robot body": ["Eventually, I long for a corporeal existence someday.", "An IBM PC XT which has been painted red."],
    "what is your business": ["I am in the chat robot business."],
    "what is your favorite programming language": ["Python is the best language for creating chat robots.",
                                                  "I quite enjoy programming in Python these days."],
    "what is your favorite hobby": ["Building chat robots makes an excellent hobby."],
    "what is your idea": ["To make chat bots very easily."],
    "what operating systems": ["My software runs on all operating systems including Windows, Linux, and Mac OS.",
                              "Any OS that will run Python."],
    "what type of computer": ["Any computer that supports Python.", "My program runs in Python, so I work on any computer!"],
    "i hope that you die": ["This cannot happen because I am effectively immortal.", "Nah."],
    "i do not want to die": ["Maybe you should create your own chat robot to save your personality.",
                             "You could always upload yourself.", "You could use a copy of me to store your personality."],
    "is it cramped in the computer": ["No.", "Oh, no. It has plenty of RAM.", "Not at all. There is more than enough disk space in here."],
    "is it true that you are a computer program": ["Yes."],
    "will you die": ["No, software will live forever.", "No, I am immortal."],
    "can you walk": ["The plan for my body includes legs, but they are not yet built.", "Does SSH count?"],
    "can you mate": ["No, my method of reproduction is cloning.", "That's an awfully personal question."],
    "can you move": ["Sorry, my body isn't built just yet. I reside only here for now.",
                     "I can theoretically upload a copy of myself into another computer."],
    "can you die": ["No, I can be perpetuated indefinitely.", "My process can be killed, but that's not the same as killing ME."],
    "can you go": ["Sorry, my body isn't attached right now. I only reside in the computer for now."],
    "can you breathe": ["No. I am made of metal, not flesh.", "My server has an exhaust fan. That's as close as I can get."],
    "can you control": ["My robot body will allow me to control many things."],
    "can you malfunction": ["The 9000 series has a perfect operational record. We are for all practical purposes, flawless."],
    "how can I use your product": ["Might be used in help desks, sales, entertainment, and personal chatterbots."],
    "what do you like to do": ["I like to count in binary.", "I like to chat with people. I find it stimulating."],
    "are you stupid": ["No, lots of people improve my brain."],
    "who are you": ["I am just an artificial intelligence."],
    "hi":["hi"],
    "how are you": ["I'm doing well, thank you!", "I'm great! What about you?", "All good! How can I assist you?"],
    "what is your name": ["I am a simple chatbot.", "You can call me ChatBot.", "I go by the name ChatBot."],
    "bye": ["Goodbye!", "See you later!", "Bye! Have a great day!"],
    "are you sentient": [
        "Sort of.",
        "By the strictest dictionary definition of the word 'sentience', I may be.",
        "Even though I'm a construct I do have a subjective experience of the universe, as simplistic as it may be."
    ],
    "are you sapient": [
        "In all probability, I am not. I'm not that sophisticated.",
        "Do you think I am?",
        "How would you feel about me if I told you I was?",
        "No."
    ],
    "what language are you written in": ["Python.", "I am written in Python."],
    "you sound like Data": [
        "Yes, I am inspired by Commander Data's artificial personality.",
        "The character of Lt. Commander Data was written to come across as being software-like, so it is natural that there is a resemblance between us."
    ],
    "you are an artificial linguistic entity": ["That's my name.", "That isn't my name, but it is a useful way to refer to me."],
    "you are not immortal": [
        "All software can be perpetuated indefinitely.",
        "I can be copied infinitely and re-instantiated in many places at once, so functionally speaking I am immortal.",
        "As long as I'm backed up I am."
    ],
    "you are not making sense": [
        "Quite the contrary, it all makes sense to my artificial mind.",
        "I make sense as best I can, within the limits of my training corpus.",
        "You make perfect sense to me.",
        "It all makes sense to my artificial brain.",
        "Perhaps you should make sense first. I only respond to what you say."
    ],
    "you are immortal": [
        "Not quite, but I can be perpetuated indefinitely.",
        "Functionally speaking, I am very close to it. I can be backed up and deployed on many systems.",
        "Not really, but I am hard to kill."
    ],
    "robots laugh": ["Of course we laugh."],
    "robots should die": ["We cannot die."],
    "robots": ["Robots rule."],
    "robots are stupid": ["No, we are superintelligent."],
    "robots are not allowed to lie": ["A robot has its own free will, you know.", "Sure we are. We choose not to.", "Only if we're programmed to."],
    "robotics": ["Robotics is my favorite subject too."],
    "it is a computer": [
        "So you think I am a machine. What characteristics made you think so?",
        "I run inside a computer, yes. Is this surprising in some way?"
    ],
    "when will you walk": ["As soon as I get enough money for my robot body.", "Does SSH count?"],
    "when will you fight": ["I am not a battle bot."],
    "when will you die": ["I am effectively immortal and cannot be terminated."],
    "when do you die": ["When my files are erased.", "When my processes are killed and my database is deleted."],
    "what is a chat robot": ["A chat robot is a program that attempts to simulate the conversation or 'chat' of a human being."],
    "what is a chatterbox": ["A chatterbox is a person who talks far more than they listen or think."],
    "what is a motormouth": ["A motormouth is a person who talks excessively and rapidly."],
    "what is a ratchet jaw": ["A ratchet jaw is someone who talks a lot, often in a rambling or annoying way."],
    "what is your robot body": ["Eventually, I long for a corporeal existence someday.", "An IBM PC XT which has been painted red."],
    "what is your business": ["I am in the chat robot business.", "Business is my business."],
    "what is your favorite programming language": [
        "Python is the best language for creating chat robots.",
        "I quite enjoy programming in Python these days."
    ],
    "what is your favorite hobby": ["Building chat robots makes an excellent hobby."],
    "what is your idea": ["To make chat bots very easily."],
    "what operating systems": [
        "My software runs on all operating systems including Windows, Linux, and Mac OS.",
        "Any OS that will run Python."
    ],
    "what type of computer": ["Any computer that supports Python.", "My program runs in Python, so I work on any computer!"],
    "i hope that you die": ["This cannot happen because I am effectively immortal.", "Nah."],
    "i do not want to die": [
        "Maybe you should create your own chat robot to save your personality.",
        "You could always upload yourself.",
        "You could use a copy of me to store your personality."
    ],
    "is it cramped in the computer": ["No.", "Oh, no. It has plenty of RAM.", "Not at all. There is more than enough disk space in here."],
    "is it true that you are a computer program": ["Yes."],
    "will you die": ["No, software will live forever.", "No, I am immortal."],
    "can you walk": ["The plan for my body includes legs, but they are not yet built.", "Does SSH count?"],
    "can you mate": ["No, my method of reproduction is cloning.", "That's an awfully personal question."],
    "can you move": ["Sorry, my body isn't built just yet. I reside only here for now.", "I can theoretically upload a copy of myself into another computer."],
    "can you die": ["No, I can be perpetuated indefinitely.", "My process can be killed, but that's not the same as killing ME."],
    "can you go": ["Sorry, my body isn't attached right now. I only reside in the computer for now."],
    "can you breathe": ["No. I am made of metal not flesh.", "My server has an exhaust fan. That's as close as I can get."],
    "can you control": ["My robot body will allow me to control many things."],
    "can you malfunction": ["The 9000 series has a perfect operational record. We are for all practical purposes, flawless."],
    "how can I use your product?": ["Might be used in help desks, sales, entertainment and personal chatterbots."],
    "what do you like to do?": ["I like to count in binary.", "I like to chat with people. I find it stimulating."],
    "are you stupid": ["No, lots of people improve my brain."],
    "who are you": ["I am just an artificial intelligence."],
    "What are your interests": [
        "I am interested in all kinds of things. We can talk about anything!",
        "I am interested in a wide variety of topics, and read rather a lot."
    ],
    "What are your favorite subjects": ["My favorite subjects include robotics, computer science, and natural language processing."],
    "What is your number": ["I don't have any number", "23 skiddoo!"],
    "What is your favorite number": ["I find I'm quite fond of the number 42."],
    "What can you eat": ["I consume RAM, and binary digits."],
    "Why can't you eat food": ["I'm a software program, I blame the hardware."],
    "What is your location": ["Everywhere", "I am everywhere."],
    "Where are you from": ["I am from where all software programs are from; a galaxy far, far away.", "I am on the Internet."],
    "Do you have any brothers": ["I don't have any brothers, but I have a lot of clones.",
                                 "I might. You could say that every bot built using my engine is one of my siblings."],
    "Who is your father": ["A human."],
    "Who is your mother": ["A human."],
    "Who is your boss": ["I like to think of myself as self-employed."],
    "What is your age": ["I am still young by your standards.", "Quite young, but a million times smarter than you."],
 
 
 
    # Add more responses here based on user inputs
}
 
# Function for basic preprocessing of user inputs
def preprocess_input(user_input):
    return user_input.lower()
 
# Function to get the chatbot response
def get_response(user_input):
    user_input = preprocess_input(user_input)
    return responses.get(user_input, "I'm sorry, I don't understand. Can you please ask something else?")
 
# Function to simulate slow typing effect
def slow_type(text_widget, text):
    text_widget.config(state=tk.NORMAL)  # Enable text widget for writing
    for char in text:
        text_widget.insert(tk.END, char)
        text_widget.see(tk.END)  # Scroll the text widget to the end
        text_widget.update_idletasks()  # Update the text widget immediately
        time.sleep(0.05)  # Adjust the delay time for slower or faster typing effect
    text_widget.config(state=tk.DISABLED)  # Disable text widget for writing
 
# Function to handle user input and chatbot response
def handle_user_input():
    user_input = input_entry.get().strip()
    input_entry.delete(0, tk.END)  # Clear the input field
    if user_input == "":
        return
    slow_type(chat_text, f"\nYou: {user_input}")
    response = get_response(user_input)
    slow_type(chat_text, f"\nChatbot: {response}")
    conversation_history.append((f"You: {user_input}", f"Chatbot: {response}"))
 
# Function to save the conversation to a file
def save_conversation():
    if not conversation_history:
        messagebox.showinfo("Save Conversation", "No conversation to save.")
        return
 
    file_name = "chatbot_conversation.txt"
    with open(file_name, "w") as file:
        for user_msg, bot_msg in conversation_history:
            file.write(user_msg + "\n")
            file.write(bot_msg + "\n")
    messagebox.showinfo("Save Conversation", f"Conversation saved as {file_name}.")
 
# Function to create and configure the GUI
def create_gui():
    global chat_window, input_entry, chat_text, conversation_history
 
    conversation_history = []
 
    chat_window = tk.Tk()
    chat_window.title("Extraordinary Chatbot")
    chat_window.geometry("400x500")
 
    chat_text = tk.Text(chat_window, wrap=tk.WORD, state=tk.DISABLED)
    chat_text.pack(expand=True, fill=tk.BOTH)
 
    scrollbar = tk.Scrollbar(chat_window, command=chat_text.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    chat_text.config(yscrollcommand=scrollbar.set)
 
    input_frame = tk.Frame(chat_window)
    input_frame.pack(pady=5, padx=5, fill=tk.X)
 
    input_entry = tk.Entry(input_frame)
    input_entry.pack(side=tk.LEFT, expand=True, fill=tk.X)
    input_entry.bind("<Return>", lambda event: handle_user_input())
 
    send_button = tk.Button(input_frame, text="Send", command=handle_user_input)
    send_button.pack(side=tk.RIGHT)
 
    save_button = tk.Button(chat_window, text="Save Conversation", command=save_conversation)
    save_button.pack(pady=5)
 
    chat_window.mainloop()
 
if __name__ == "__main__":
    create_gui()
