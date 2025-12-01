import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk


def analyze_chat():
    global current_chat_file
    if not current_chat_file:
        return

    with open(current_chat_file, "r", encoding="utf-8") as file:
        chat_lines = file.readlines()

    timestamps, participants, messages = [], [], []
    for line in chat_lines:
        line = line.strip()
        if len(line) > 0:
            parts = line.split(" - ")
            if len(parts) == 2:
                timestamp_part, message_part = parts
                timestamp, participant_message = timestamp_part.split(" ", 1)
                if ": " in participant_message:
                    participant, message = participant_message.split(": ", 1)
                else:
                    participant = participant_message
                    message = ""
                timestamps.append(timestamp)
                participants.append(participant)
                messages.append(message)

    data = {"Timestamp": timestamps,
            "Participant": participants, "Message": messages}
    df = pd.DataFrame(data)

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])

    df["Month"] = df["Timestamp"].dt.strftime("%Y-%m")

    message_counts = df["Month"].value_counts().sort_index()

    # Calculate the average message count
    average_message_count = message_counts.mean()

    plt.figure(figsize=(10, 6))
    message_counts.plot(kind="bar", rot=45, color="skyblue")
    plt.title("WhatsApp Chat Message Frequency by Month",
              fontsize=14, fontweight="bold")
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("Number of Messages", fontsize=12)
    plt.tight_layout()
    plt.savefig("message_frequency.png")
    plt.close()

    chart_image = Image.open("message_frequency.png")
    chart_image = ImageTk.PhotoImage(chart_image)
    chart_label.config(image=chart_image)
    chart_label.image = chart_image

    # Update the label to display the average message count
    average_label.config(
        text=f"Average Messages: {average_message_count:.2f}")


def import_file():
    global current_chat_file
    current_chat_file = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")])
    if current_chat_file:
        chat_file_label.config(text=f"Current Chat File: {current_chat_file}")
        analyze_chat()


root = tk.Tk()
root.title("WhatsApp Chat Message Frequency Analyzer")

# Configure grid weights to center the elements
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

title_label = tk.Label(root, text="WhatsApp Chat Message Frequency Analyzer",
                       font=("Helvetica", 20), pady=10)
title_label.grid(row=0, column=0, columnspan=2)

description_label = tk.Label(
    root, text="Analyze your WhatsApp chat message frequency by month.", font=("Helvetica", 12))
description_label.grid(row=1, column=0, columnspan=2)

import_button = ttk.Button(root, text="Import Chat File", command=import_file)
import_button.grid(row=2, column=0, columnspan=2, pady=10)

chat_file_label = tk.Label(
    root, text="Current Chat File: None", font=("Helvetica", 10))
chat_file_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

chart_label = tk.Label(root)
chart_label.grid(row=4, column=0, columnspan=2)

average_label = tk.Label(
    root, text="Average Messages: N/A", font=("Helvetica", 12))
average_label.grid(row=0, column=1, sticky="ne", padx=10, pady=10)

current_chat_file = None

root.mainloop()
