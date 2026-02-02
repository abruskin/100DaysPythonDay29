import json
from json import JSONDecodeError
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
FONT = ("Arial", 14, "normal")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8,10))]
    password_symbols=[choice(symbols) for _ in range(randint(2,4))]
    password_numbers=[choice(numbers) for _ in range(randint(2,4))]

    password_list=password_numbers+password_symbols+password_letters

    shuffle(password_list)

    password = "".join(password_list)
    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def search():
    website_name=website_entry.get()
    try:
        with open("data.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message=f"Sorry, {website_name} was not found")
    else:
        try:
            data[website_name]
        except KeyError:
            messagebox.showinfo(title="Error", message=f"Sorry, {website_name} was not found")
        else:
            email_value = data[website_name]["email"]
            password_value = data[website_name]["password"]
            messagebox.showinfo(title=f"{website_name}", message=f"Email: {email_value} \n Password: {password_value}")

def save_password():
    website_name=website_entry.get()
    username= email_entry.get()
    password=password_entry.get()
    new_data={website_name: {
        "email" : username,
        "password": password
    }}
    if password=="" or website_name == "":
        messagebox.showinfo(title="blank fields", message="you've left at least one field blank. look again")
    else:
        try:
            with open("data.json", "r") as f:
                data = json.load(f)

        except FileNotFoundError :
            with open("data.json", "w") as f:
                json.dump(new_data, f, indent=4)
        except JSONDecodeError:
            with open("data.json", "w") as f:
                json.dump(new_data, f, indent=4)
        else:
            data.update(new_data)

            with open("data.json", "w") as f:
                json.dump(data, f, indent=4)

        finally:
            website_entry.delete(0, END)
            email_entry.delete(0, END)
            email_entry.insert(0, "ruskin.amanda@gmail.com")
            password_entry.delete(0, END)
            website_entry.focus()
# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("My Pass")
window.config(padx=50,  pady=50)

canvas=Canvas(width=200, height=200,  highlightthickness=0)
tomato_img=PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=tomato_img)
canvas.grid(row=0, column=1)


website_label=Label(text="Website:",  font=FONT)
website_label.grid(row=1, column=0)
website_name=StringVar()
website_entry=Entry( width=21, textvariable=website_name)
website_entry.focus()
website_entry.grid(row=1, column=1)

website_search_button=Button(text="Search", highlightthickness=0, borderwidth=0, command=search)
website_search_button.grid(row=1, column=2)

email_label=Label(text="Email/Username:",  font=FONT)
email_label.grid(row=2, column=0)
username=StringVar()
email_entry=Entry( width=35, textvariable=username)
email_entry.insert(0, "ruskin.amanda@gmail.com")
email_entry.grid(row=2, column=1, columnspan=2)

password_label=Label(text="Password:",  font=FONT)
password_label.grid(row=3, column=0)
password=StringVar()
password_entry=Entry(width=21, textvariable=password)
password_entry.grid(row=3, column=1)

generate_password_button=Button(text="Generate Password", highlightthickness=0, borderwidth=0, command=generate_password)
generate_password_button.grid(row=3, column=2)

add_button=Button(text="Add", highlightthickness=0, borderwidth=0, width=36, command=save_password )
add_button.grid(row=4, column=1, columnspan=2)

window.mainloop()




