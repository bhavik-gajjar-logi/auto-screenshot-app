import tkinter as tk
from tkinter import ttk
import threading
import time
import os
from datetime import datetime
import mss
from PIL import Image
import keyboard

# =========================
# CONFIG
# =========================
OUTPUT_DIR = "screenshots"
HOTKEY = "ctrl+shift+s"

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

running = False

# =========================
# CAPTURE FUNCTION
# =========================
def capture_screen():
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        img = sct.grab(monitor)

        filename = datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")
        filepath = os.path.join(OUTPUT_DIR, filename)

        image = Image.frombytes("RGB", img.size, img.rgb)
        image.save(filepath)

        return filename

# =========================
# AUTO CAPTURE LOOP
# =========================
def auto_capture(interval, status_label):
    global running

    while running:
        filename = capture_screen()
        status_label.config(text=f"Captured: {filename}", foreground="green")
        time.sleep(interval)

# =========================
# START AUTO CAPTURE
# =========================
def start_capture(interval_var, status_label):
    global running

    if running:
        return

    interval = interval_var.get()

    if interval <= 0:
        status_label.config(text="Invalid interval", foreground="red")
        return

    running = True

    thread = threading.Thread(
        target=auto_capture,
        args=(interval, status_label),
        daemon=True
    )
    thread.start()

    status_label.config(text="Auto Capture Started", foreground="blue")

# =========================
# STOP AUTO CAPTURE
# =========================
def stop_capture(status_label):
    global running
    running = False
    status_label.config(text="Stopped", foreground="red")

# =========================
# MANUAL CAPTURE
# =========================
def manual_capture(status_label):
    filename = capture_screen()
    status_label.config(text=f"Manual: {filename}", foreground="green")

# =========================
# GUI
# =========================
def create_gui():
    root = tk.Tk()
    root.title("Auto Screenshot Tool")
    root.geometry("400x400")
    root.configure(bg="#1e1e2f")  # Dark background

    # =========================
    # FONTS
    # =========================
    TITLE_FONT = ("Segoe UI", 16, "bold")
    LABEL_FONT = ("Segoe UI", 10)
    BUTTON_FONT = ("Segoe UI", 10, "bold")

    # =========================
    # CARD FRAME
    # =========================
    card = tk.Frame(root, bg="#2c2c3e", bd=0)
    card.pack(padx=20, pady=20, fill="both", expand=True)

    # =========================
    # TITLE
    # =========================
    tk.Label(
        card,
        text="📸 Auto Screenshot",
        font=TITLE_FONT,
        fg="white",
        bg="#2c2c3e"
    ).pack(pady=(15, 10))

    # =========================
    # INTERVAL INPUT
    # =========================
    tk.Label(
        card,
        text="Interval (seconds)",
        font=LABEL_FONT,
        fg="#bbbbbb",
        bg="#2c2c3e"
    ).pack()

    interval_var = tk.IntVar(value=5)

    interval_entry = tk.Entry(
        card,
        textvariable=interval_var,
        font=("Segoe UI", 11),
        justify="center",
        bd=0,
        bg="#3a3a4f",
        fg="white",
        insertbackground="white"
    )
    interval_entry.pack(pady=8, ipady=5, ipadx=10)

    # =========================
    # BUTTON STYLE
    # =========================
    def create_button(text, command, color):
        return tk.Button(
            card,
            text=text,
            command=command,
            font=BUTTON_FONT,
            bg=color,
            fg="white",
            activebackground=color,
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=6
        )

    # =========================
    # BUTTONS
    # =========================
    create_button(
        "▶ Start Auto Capture",
        lambda: start_capture(interval_var, status_label),
        "#4CAF50"
    ).pack(pady=5)

    create_button(
        "⏹ Stop",
        lambda: stop_capture(status_label),
        "#f44336"
    ).pack(pady=5)

    create_button(
        "📸 Manual Capture",
        lambda: manual_capture(status_label),
        "#2196F3"
    ).pack(pady=5)

    # =========================
    # STATUS
    # =========================
    status_label = tk.Label(
        card,
        text="Idle",
        font=("Segoe UI", 10),
        fg="#00d4ff",
        bg="#2c2c3e"
    )
    status_label.pack(pady=10)

    # =========================
    # HOTKEY
    # =========================
    tk.Label(
        card,
        text="Hotkey: Ctrl + Shift + S",
        font=("Segoe UI", 9),
        fg="#888",
        bg="#2c2c3e"
    ).pack(pady=(0, 10))

    keyboard.add_hotkey(HOTKEY, lambda: manual_capture(status_label))

    root.mainloop()

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    create_gui()