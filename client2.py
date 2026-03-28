# --- Client Code ---
import socket
import threading
import tkinter as tk
from tkinter import messagebox


def connect_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('192.168.254.245', 9999))
    messagebox.showinfo("Client", "Connected to the server")

    def listen_to_server():
        while True:
            try:
                msg = client.recv(1024).decode('utf-8')
                if not msg:
                    break

                listbox_chat.insert(tk.END, f"Server: {msg}")
            except Exception as e:
                messagebox.showerror("Error", f"Client error: {e}")
                break

    threading.Thread(target=listen_to_server, daemon=True).start()

    def send_message(event=None):
        message = entry_message.get()
        if message:
            try:
                client.send(message.encode('utf-8'))
                listbox_chat.insert(tk.END, f"You: {message}")
                entry_message.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Error", f"Message send error: {e}")

    send_button.config(command=send_message)

    entry_message.bind("<Return>", send_message)


# --- GUI Setup for Client ---
client_window = tk.Tk()
client_window.title("Client Application")
client_window.geometry("400x500")

listbox_chat = tk.Listbox(client_window, height=20, width=50)
listbox_chat.pack(pady=10)

entry_message = tk.Entry(client_window, width=40)
entry_message.pack(pady=5)

send_button = tk.Button(client_window, text="Send Message")
send_button.pack(pady=5)

button_connect_client = tk.Button(
    client_window, text="Connect to Server", command=connect_client)
button_connect_client.pack(pady=5)

button_quit = tk.Button(client_window, text="Quit", command=client_window.quit)
button_quit.pack(pady=5)

client_window.mainloop()
