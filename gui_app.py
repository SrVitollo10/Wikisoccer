import tkinter as tk
from tkinter import scrolledtext
import threading
from app.tutor import SoccerTutor

tutor = SoccerTutor()


# ==================================
# FUNCIONES PRINCIPALES
# ==================================

def send_message(event=None):
    text = entry.get().strip()

    if not text:
        return

    add_message("user", text)
    entry.delete(0, tk.END)

    send_btn.config(state="disabled")

    threading.Thread(
        target=process_response,
        args=(text,),
        daemon=True
    ).start()


def process_response(text):
    try:
        response = tutor.respond(text)
    except Exception as e:
        response = f"Error: {e}"

    root.after(0, lambda: finish_response(response))


def finish_response(response):
    add_message("bot", response)
    send_btn.config(state="normal")


def add_message(sender, message):
    chat.configure(state="normal")

    if sender == "user":
        chat.insert(tk.END, "\n👤 Tú\n", "user_title")
        chat.insert(tk.END, f"{message}\n", "user_text")

    else:
        chat.insert(tk.END, "\n⚽ Maestro de Fútbol\n", "bot_title")
        chat.insert(tk.END, f"{message}\n", "bot_text")

    chat.configure(state="disabled")
    chat.yview(tk.END)


def clear_chat():
    chat.configure(state="normal")
    chat.delete("1.0", tk.END)

    insert_intro()

    chat.configure(state="disabled")


def exit_app():
    root.destroy()


def insert_intro():
    chat.insert(
        tk.END,
        "⚽ Maestro de Fútbol\n",
        "bot_title"
    )

    chat.insert(
        tk.END,
        "Hola, soy tu asistente especializado exclusivamente en fútbol.\n"
        "Puedo ayudarte con:\n"
        "• historia del fútbol\n"
        "• jugadores\n"
        "• tácticas\n"
        "• reglas\n"
        "• entrenamientos\n\n"
        "Hazme una pregunta relacionada con fútbol.\n",
        "bot_text"
    )


# ==================================
# VENTANA PRINCIPAL
# ==================================

root = tk.Tk()
root.title("Maestro de Fútbol")
root.attributes("-fullscreen", True)
root.configure(bg="#07111f")


# ==================================
# HEADER
# ==================================

header = tk.Frame(root, bg="#03101d", height=100)
header.pack(fill="x")

title = tk.Label(
    header,
    text="⚽ MAESTRO DE FÚTBOL",
    font=("Segoe UI", 30, "bold"),
    fg="white",
    bg="#03101d"
)

subtitle = tk.Label(
    header,
    text="Asistente inteligente especializado en fútbol",
    font=("Segoe UI", 13),
    fg="#8fa8c0",
    bg="#03101d"
)

title.pack(pady=(10, 0))
subtitle.pack()


# ==================================
# CHAT FRAME
# ==================================

chat_frame = tk.Frame(root, bg="#07111f")
chat_frame.pack(fill="both", expand=True, padx=40, pady=20)

chat = scrolledtext.ScrolledText(
    chat_frame,
    wrap=tk.WORD,
    font=("Segoe UI", 13),
    bg="#0f1b2a",
    fg="white",
    relief="flat",
    insertbackground="white",
    padx=20,
    pady=20
)

chat.pack(fill="both", expand=True)


# ==================================
# ESTILOS TEXTO
# ==================================

chat.tag_config(
    "user_title",
    foreground="#66c2ff",
    font=("Segoe UI", 12, "bold")
)

chat.tag_config(
    "bot_title",
    foreground="#00ff99",
    font=("Segoe UI", 12, "bold")
)

chat.tag_config(
    "user_text",
    foreground="white",
    font=("Segoe UI", 12)
)

chat.tag_config(
    "bot_text",
    foreground="#d6f5e8",
    font=("Segoe UI", 12)
)


# ==================================
# INTRODUCCIÓN INICIAL
# ==================================

chat.configure(state="normal")
insert_intro()
chat.configure(state="disabled")


# ==================================
# INPUT FRAME
# ==================================

bottom = tk.Frame(root, bg="#03101d", height=90)
bottom.pack(fill="x")

entry = tk.Entry(
    bottom,
    font=("Segoe UI", 14),
    bg="#0f1b2a",
    fg="white",
    insertbackground="white",
    relief="flat"
)

entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=20,
    pady=20,
    ipady=12
)


# ==================================
# BOTONES
# ==================================

send_btn = tk.Button(
    bottom,
    text="Enviar",
    font=("Segoe UI", 12, "bold"),
    bg="#00aa55",
    fg="white",
    relief="flat",
    padx=20,
    command=send_message
)

send_btn.pack(side="left", padx=10)


clear_btn = tk.Button(
    bottom,
    text="Limpiar",
    font=("Segoe UI", 12),
    bg="#444",
    fg="white",
    relief="flat",
    padx=20,
    command=clear_chat
)

clear_btn.pack(side="left", padx=10)


exit_btn = tk.Button(
    bottom,
    text="Salir",
    font=("Segoe UI", 12),
    bg="#aa2222",
    fg="white",
    relief="flat",
    padx=20,
    command=exit_app
)

exit_btn.pack(side="left", padx=10)


# ==================================
# ENTER
# ==================================

root.bind("<Return>", send_message)


# ==================================
# EJECUCIÓN
# ==================================

root.mainloop()