import tkinter as tk
from tkinter import Frame, Label, Button
from number_entry import IntEntry
import random

def main():
    root = tk.Tk()
    root.option_add("*Font", "Helvetica 12")
    frame_main = Frame(root)
    frame_main.master.title("Dice")
    frame_main.pack(padx=3, pady=3, fill=tk.BOTH,expand=True)
    setup_main(frame_main)
    frame_main.mainloop()

def setup_main(frame):
    label_sides = Label(frame, text="Enter the number of sides on the dice (2-20):")
    label_sides.grid(row=0, column=0, padx=2, pady=2)
    entry_sides = IntEntry(frame, width=2, lower_bound=2, upper_bound=20)
    entry_sides.grid(row=0, column=1, padx=2, pady=2)
    label_count = Label(frame, text="Enter the number of dice to roll (1-10):")
    label_count.grid(row=1, column=0, padx=2, pady=2)
    entry_count = IntEntry(frame, width=2, lower_bound=1, upper_bound=10)
    entry_count.grid(row=1, column=1, padx=2, pady=2)
    button_roll = Button(frame, text="Roll")
    button_roll.grid(row=2, column=0, padx=2, pady=2)
    label_result = Label(frame, text="")
    label_result.grid(row=3, column=0, padx=2, pady=5)

    def roll_dice(sides, count):
        sum = 0
        roll_text = ""
        for roll in range(count):
            die_roll=random.randint(1, sides)
            sum += die_roll
            roll_text += f"{die_roll} "
        roll_text += f"Total: {sum}"
        return roll_text

    def roll_action():
        try:
            sides = entry_sides.get()
        except ValueError:
            label_result.config(text="You must enter a valid number of sides")
            return
        try:
            count = entry_count.get()
        except ValueError:
            label_result.config(text="You must enter a valid number of dice")
            return
        label_text=roll_dice(sides, count)
        label_result.config(text=label_text)

    button_roll.config(command=roll_action)

if __name__ == "__main__":
    main()