from main import *
from tkinter import *
import tkinter as tk
import customtkinter as ctk
from tkinter import ttk
from PIL import ImageTk, Image
window = ctk.CTk()
window.title("Virtual Pet")
window.geometry("700x525") #width x height
window.resizable(False, False)#user cannot resize window
window.configure(fg_color="#006064") #window color
bg_source = Image.open("main_background.png")
bg_tiled = Image.new("RGB", (1050, 788))
for x in range(0, 1050, bg_source.width):
    for y in range(0, 788, bg_source.height):
        bg_tiled.paste(bg_source, (x, y))
bg_img = ImageTk.PhotoImage(bg_tiled)
bg_label = tk.Label(window, image=bg_img)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
bg_label.lower()
balance_label = ctk.CTkLabel(window, text="Balance: $100", bg_color="transparent",
    fg_color="transparent", text_color="white", font=("Arial", 16, "bold"))
balance_label.place_forget()
pet = None
chore_ready = True
# SECTION: FRAMES
top_frame = tk.Frame(window, bg="#006064")
top_frame.pack(pady=50)
bottom_frame = tk.Frame(window, bg="#006064")
bottom_frame.pack_forget()
chores_frame = tk.Frame(window, bg="#006064")
chores_frame.place_forget()
hunger_bar = ttk.Progressbar(bottom_frame, length=150, maximum=100, value=50)
hunger_bar.grid(row=6, column=0, padx=20, pady=(0, 5))
happiness_bar = ttk.Progressbar(bottom_frame, length=150, maximum=100, value=50)
happiness_bar.grid(row=9, column=0, padx=20, pady=(0, 5))
health_bar = ttk.Progressbar(bottom_frame, length=150, maximum=100, value=50)
health_bar.grid(row=12, column=0, padx=20, pady=(0, 5))
cleanliness_bar = ttk.Progressbar(bottom_frame, length=150, maximum=100, value=50)
cleanliness_bar.grid(row=15, column=0, padx=20, pady=(0, 5))

dog_img = ctk.CTkImage(Image.open("dog.png").resize((200, 200), Image.NEAREST), size=(200, 200))
cat_img = ctk.CTkImage(Image.open("cat.png").resize((200, 200), Image.NEAREST), size=(200, 200))

# SECTION: LABELS
# Top Label
ctk.CTkLabel(top_frame, text="Virtual Pet", fg_color="transparent", text_color="#FFFFFF", font=("Arial", 40, "bold")).pack(pady=10)
# Stats Label
stats_label = ctk.CTkLabel(bottom_frame, text="Stats: ", fg_color="transparent", text_color="white")
stats_label.grid(row=6, column=1, padx=10)
# Chore Frame Labels
ctk.CTkLabel(chores_frame, text="Chores", fg_color="transparent", text_color="white", font=("Arial", 14, "bold")).pack()
# Bottom Frame Labels
ctk.CTkLabel(bottom_frame, text="Hunger", fg_color="transparent", text_color="white").grid(row=5, column=0, sticky="w", padx=20)
ctk.CTkLabel(bottom_frame, text="Happiness", fg_color="transparent", text_color="white").grid(row=8, column=0, sticky="w", padx=20)
ctk.CTkLabel(bottom_frame, text="Health", fg_color="transparent", text_color="white").grid(row=11, column=0, sticky="w", padx=20)
ctk.CTkLabel(bottom_frame, text="Cleanliness", fg_color="transparent", text_color="white").grid(row=14, column=0, sticky="w", padx=20)
ctk.CTkLabel(top_frame, text="Welcome!, What is your name?", fg_color="transparent", text_color="#FFFFFF", font=("Arial", 20)).pack()
name_Entry = ctk.CTkEntry(top_frame, width=300)
name_Entry.pack(pady=10)
ctk.CTkLabel(top_frame, text="What is your pet's name?", fg_color="transparent", text_color="#FFFFFF", font=("Arial", 20)).pack()
image_label = ctk.CTkLabel(bottom_frame, text="", image=dog_img, fg_color="transparent", width=200, height=200)
image_label.grid(row=0, column=0, rowspan=5, padx=20)
validation_label = ctk.CTkLabel(top_frame, text="", fg_color="transparent", text_color="#FFFFFF")
validation_label.pack()
hunger_pct = ctk.CTkLabel(bottom_frame, text="50%", fg_color="transparent", text_color="white")
hunger_pct.grid(row=7, column=0, padx=20)
happiness_pct = ctk.CTkLabel(bottom_frame, text="50%", fg_color="transparent", text_color="white")
happiness_pct.grid(row=10, column=0, padx=20)
health_pct = ctk.CTkLabel(bottom_frame, text="100%", fg_color="transparent", text_color="white")
health_pct.grid(row=13, column=0, padx=20)
cleanliness_pct = ctk.CTkLabel(bottom_frame, text="100%", fg_color="transparent", text_color="white")
cleanliness_pct.grid(row=16, column=0, padx=20)
# SECTION: BUTTONS
# Quit Button
ctk.CTkButton(bottom_frame, text="Quit Game", font=("Arial", 20), fg_color="#378ADD", text_color="white", command=window.destroy).grid(row=4, column=1, pady=8)
# Chores Buttons
ctk.CTkButton(chores_frame, text="Wash the dishes ($10)", command=lambda: do_chore(10)).pack()
ctk.CTkButton(chores_frame, text="Mow the lawn ($20)", command=lambda: do_chore(20)).pack()
ctk.CTkButton(chores_frame, text="Clean your room ($15)", command=lambda: do_chore(15)).pack()

#SECTION: ENTRIES
pet_name_Entry = ctk.CTkEntry(top_frame, width=300)
pet_name_Entry.pack(pady=10)
species_var = tk.StringVar(window)
species_var.set("Dog")
ctk.CTkOptionMenu(top_frame, variable=species_var, values=["Dog", "Cat"]).pack(pady=10)


# SECTION: GAME FUNCTIONS
def on_start():
    global pet
    name = name_Entry.get()
    if name == "":
        validation_label.configure(text="Please enter your name!")
        return
    pet_name = pet_name_Entry.get()
    if pet_name == "":
        validation_label.configure(text="Please enter your pet's name!")
        return
    species = species_var.get()
    if species == "Dog":
        image_label.configure(image=dog_img)
    else:
        image_label.configure(image=cat_img)
    top_frame.pack_forget()
    chores_frame.place(x=10, y=10)
    balance_label.place(x=550, y=10)
    bottom_frame.pack()
    pet = create_pet(species, name, pet_name)
    update_stats()
# Some buttons have to be defined after their function
start_button = ctk.CTkButton(top_frame, text="Start", font=("Arial", 20),  fg_color="#378ADD", text_color="white", command=on_start)
start_button.pack()
def game_tick():
    if pet is None:
        window.after(8000, game_tick)
        return
    pet["hunger"] += 5
    pet["cleanliness"] -= 2
    pet["hunger"] = min(100, max(0, pet["hunger"]))
    pet["cleanliness"] = min(100, max(0, pet["cleanliness"]))
    if pet["hunger"] >= 80:
        pet["health"] -= 5
        pet["health"] = min(100, max(0, pet["health"]))
    update_stats()
    window.after(8000, game_tick)

def do_chore(amount):
    global chore_ready, pet
    if pet is None:
        return
    if not chore_ready:
        stats_label.configure(text="You cannot complete a chore right now.")
        return
    pet["balance"] += amount
    chore_ready = False
    update_stats()
    window.after(30000, reset_chore)

def reset_chore():
    global chore_ready
    chore_ready = True

def update_stats():
    if pet is None: 
        stats_label.configure(text="Please Click Start First!")
        return
    hunger_bar["value"] = pet["hunger"]
    happiness_bar["value"] = pet["happiness"]
    health_bar["value"] = pet["health"]
    cleanliness_bar["value"] = pet["cleanliness"]
    hunger_pct.configure(text=f"{pet['hunger']}%")
    happiness_pct.configure(text=f"{pet['happiness']}%")
    health_pct.configure(text=f"{pet['health']}%")
    cleanliness_pct.configure(text=f"{pet['cleanliness']}%")
    stats_label.configure(text=f"Total Spent: {pet['total_spent']}\nMood: {get_mood(pet)}")
    balance_label.configure(text=f"Balance: ${pet['balance']}")

def on_feed():
    if pet is None: 
        stats_label.configure(text="Please Click Start First!")
        return
    feed_pet(pet)
    update_stats()
ctk.CTkButton(bottom_frame, text="Feed Pet", font=("Arial", 20), fg_color="#378ADD", text_color="white",  command=on_feed).grid(row=0, column=1, pady=8)

def on_play():
    if pet is None: 
        stats_label.configure(text="Please Click Start First!")
        return
    play_with_pet(pet)
    update_stats()
ctk.CTkButton(bottom_frame, text="Play With Pet", font=("Arial", 20), fg_color="#378ADD", text_color="white",  command=on_play).grid(row=1, column=1, pady=8)

def on_clean():
    if pet is None:
        stats_label.configure(text="Please Click Start First!")
        return
    clean_pet(pet)
    update_stats()
ctk.CTkButton(bottom_frame, text="Clean Pet", font=("Arial", 20), fg_color="#378ADD", text_color="white",  command=on_clean).grid(row=3, column=1, pady=8)

def on_vet():
    if pet is None: 
        stats_label.configure(text="Please Click Start First!")
        return
    vet_visit(pet)
    update_stats()
ctk.CTkButton(bottom_frame, text="Take Pet To Vet", font=("Arial", 20), fg_color="#378ADD", text_color="white",  command=on_vet).grid(row=2, column=1, pady=8)

def clicker():
    global pop
    pop = Toplevel(window)
    pop.title("How To Play")
    pop.geometry("470x400")
    pop.config(bg="skyblue")

    pop_label = Label(pop, text="Enter your name and your pet's name into the text \nboxes\n\nChoose the pet type you would like from the drop \ndown menu\n\nClick buttons on next page to take care of your pet \nand do chores\n\nHave Fun!", bg="skyblue", fg="black", font=("helvetica", 15), justify="center")
    pop_label.pack(pady=10)

    pop_label2 = Label(pop, text="Do You Wish To Continue?", bg="skyblue", fg="black", font=("helvetica", 15))
    pop_label2.pack(pady=20)
    inf_frame = Frame(pop, bg="skyblue")
    inf_frame.pack(pady=5)

    yes = Button(inf_frame, text="Yes", command=pop.destroy , bg="white", width=8, height=1)
    yes.grid(row=0, column=1)

    no = Button(inf_frame, text="No", command=window.destroy , bg="white", width=8, height=1)
    no.grid(row=0, column=2)

# Instructions Pop Up Button
inf_button = Button(window, text="How To Play", command=clicker)
inf_button.pack(pady=5)


window.after(8000, game_tick)
window.mainloop()