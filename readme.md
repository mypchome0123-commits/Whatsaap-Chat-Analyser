# WHATSAPP CHAT FREQUENCY ANALYZER

This is the pyhton application that analyse the frequency of the whatsapp chat.

## CODE EXPLANATION:

1. The code first imports necessary libraries for data manipulation (pandas), visualization (matplotlib), GUI creation (tkinter), and image handling (Pillow).
2. The analyze_chat function is used to read and analyze the WhatsApp chat data from a text file. It extracts timestamps, participants, and messages, calculates message frequencies by month, and displays the results.
3. The import_file function opens a file dialog for users to select a chat text file for analysis.
4. The main GUI window is created using tkinter, and grid weights are configured to center the elements.
5. Various GUI elements, including labels, buttons, and image display areas, are created and placed in the window.
6. The tkinter main loop (root.mainloop()) starts the application, allowing users to interact with the GUI.

This application provides a user-friendly way to analyze WhatsApp chat message frequency and visualize the results.

## INSTALLATION

```bash
pip install -r requirements.txt
```

```bash
python main.py
```
