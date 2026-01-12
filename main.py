from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
#---------------------------SAVING PROGRESS----------------------
try:
    csv_file = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    csv_file = pandas.read_csv("data/french_words.csv")
finally:
    to_learn = csv_file.to_dict(orient="records")

def delete_word():
    to_learn.remove(current_card)
    df = pandas.DataFrame(to_learn)
    df.to_csv("data/words_to_learn.csv", index=False)
    generate_random_word()


#---------------------------FLIP THE CARDS----------------------

def flip_card():
    english_word = current_card["English"]
    canvas.itemconfig(card_image, image=card_back_image)
    canvas.itemconfig(language_text, text="English", fill="white")
    canvas.itemconfig(word_text, text=english_word, fill="white")

#-------------------------GENERATE FLASH CARDS---------------------

def generate_random_word():
    global flip_timer, current_card
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_image, image=card_front_image)
    canvas.itemconfig(language_text, text="French", fill="black")
    canvas.itemconfig(word_text, text=current_card["French"], fill="black")
    flip_timer = window.after(3000,flip_card)

#----------------------------------UI----------------------------------------
window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000,flip_card)

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)

card_front_image = PhotoImage(file="images/card_front.png")
card_back_image = PhotoImage(file="images/card_back.png")
card_image = canvas.create_image(400, 264, image=card_front_image)

language_text = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))

word_text = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"))

canvas.grid(column=0, row=0, columnspan=2)

wrong_button_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_button_image, highlightthickness=0, command=generate_random_word)
wrong_button.grid(column=0, row=1)

right_button_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_button_image, highlightthickness=0, command=delete_word)
right_button.grid(column=1, row=1)

generate_random_word()

window.mainloop()