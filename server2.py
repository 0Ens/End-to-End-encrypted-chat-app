import socket
import threading
import tkinter as tk
from tkinter import messagebox
import queue

# --- Server Functions ---


def start_server():
    def accept_client_connections():
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind(('0.0.0.0', 9999))
        server.listen(1)
        messagebox.showinfo(
            "Server", "Server started and waiting for connections...")

        while True:
            client, addr = server.accept()

            global client_connection
            client_connection = client
            messagebox.showinfo(
                "Server", f"Connection established with {addr}")
            threading.Thread(target=handle_client, args=(
                client,), daemon=True).start()

    def handle_client(client):
        while True:
            try:
                msg = client.recv(1024).decode('utf-8')
                if not msg:
                    break

                message_queue.put(f"Client: {msg}")
            except Exception as e:
                messagebox.showerror("Error", f"Server error: {e}")
                break
        client.close()

    def update_chat():
        while not message_queue.empty():
            msg = message_queue.get()
            listbox_chat.insert(tk.END, msg)
        server_window.after(100, update_chat)

    def send_message(event=None):
        message1 = entry_message1.get()
        if message1:
            try:

                if client_connection:
                    client_connection.send(message1.encode('utf-8'))
                    listbox_chat.insert(tk.END, f"You: {message1}")
                    entry_message1.delete(0, tk.END)
                else:
                    messagebox.showerror("Error", "No client connected.")
            except Exception as e:
                messagebox.showerror("Error", f"Message send error: {e}")

    global client_connection
    client_connection = None

    global message_queue
    message_queue = queue.Queue()

    # Start accepting client connections in a separate thread
    threading.Thread(target=accept_client_connections, daemon=True).start()

    server_window.after(100, update_chat)

    # Configure send button action
    send_button1.config(command=send_message)

    entry_message1.bind("<Return>", send_message)


# --- GUI Setup for Server ---
def create_server_gui():
    global server_window
    server_window = tk.Tk()
    server_window.title("Server Application")
    server_window.geometry("400x500")

    global listbox_chat, entry_message1, send_button1
    listbox_chat = tk.Listbox(server_window, height=20, width=50)
    listbox_chat.pack(pady=20)

    button_start_server = tk.Button(
        server_window, text="Start Server", command=start_server)
    button_start_server.pack(pady=5)

    entry_message1 = tk.Entry(server_window, width=40)
    entry_message1.pack(pady=5)

    send_button1 = tk.Button(server_window, text="Send Message")
    send_button1.pack(pady=5)

    button_quit = tk.Button(server_window, text="Quit",
                            command=server_window.quit)
    button_quit.pack(pady=5)

    server_window.mainloop()


if __name__ == "__main__":
    create_server_gui()
