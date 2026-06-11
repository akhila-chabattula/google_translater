import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

def translate_text():
    try:
        text = input_text.get("1.0", tk.END).strip()

        if not text:
            messagebox.showwarning("Warning", "Please enter text!")
            return

        src_lang = languages[source_menu.get()]
        dest_lang = languages[target_menu.get()]

        translated = GoogleTranslator(
            source=src_lang,
            target=dest_lang
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))
    messagebox.showinfo("Success", "Text Copied!")

root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("700x500")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

tk.Label(root, text="Enter Text:",
         font=("Arial", 12, "bold")).pack(pady=5)

input_text = tk.Text(root, height=8, width=70)
input_text.pack()

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Source Language").grid(row=0, column=0, padx=10)
tk.Label(frame, text="Target Language").grid(row=0, column=1, padx=10)

source_menu = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly"
)
source_menu.current(0)
source_menu.grid(row=1, column=0)

target_menu = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly"
)
target_menu.current(1)
target_menu.grid(row=1, column=1)

tk.Button(
    root,
    text="Translate",
    command=translate_text
).pack(pady=10)

tk.Label(root, text="Translated Text:",
         font=("Arial", 12, "bold")).pack()

output_text = tk.Text(root, height=8, width=70)
output_text.pack()

tk.Button(
    root,
    text="Copy",
    command=copy_text
).pack(pady=10)

root.mainloop()