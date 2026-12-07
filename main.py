
import os
import sys
import json
import winreg
import customtkinter as ctk
from tkinter import filedialog, messagebox

APP_NAME = "MyFolderAssistant"
APP_VERSION = "1.0.0"

APP_DIR = os.path.join(
    os.environ["APPDATA"], APP_NAME
)
CONFIG_FILE = os.path.join(APP_DIR, "settings.json")

os.makedirs(APP_DIR, exist_ok=True)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def load_settings():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass

    return {"folder": "", "startup": False}


settings = load_settings()


def save_settings():
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(settings, f, ensure_ascii=False, indent=4)


def get_app_path():
    if getattr(sys, "frozen", False):
        return sys.executable
    return sys.executable + ' "' + os.path.abspath(__file__) + '"'


def set_startup(enabled):
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            key_path,
            0,
            winreg.KEY_SET_VALUE
        ) as key:

            if enabled:
                winreg.SetValueEx(
                    key, APP_NAME, 0,
                    winreg.REG_SZ,
                    '"' + get_app_path() + '"'
                )
            else:
                try:
                    winreg.DeleteValue(key, APP_NAME)
                except FileNotFoundError:
                    pass

        settings["startup"] = enabled
        save_settings()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def choose_folder():
    folder = filedialog.askdirectory(
        title="Select your folder"
    )

    if folder:
        settings["folder"] = folder
        save_settings()
        folder_label.configure(text=folder)


def show_about():
    messagebox.showinfo(
        "About Us",
        f"{APP_NAME}\n"
        f"Version: {APP_VERSION}\n\n"
        "Developed by YOUR NAME\n"
        "All Rights Reserved."
    )


def toggle_startup():
    set_startup(startup_switch.get())


app = ctk.CTk()
app.title(APP_NAME)
app.geometry("520x400")
app.resizable(False, False)

title = ctk.CTkLabel(
    app,
    text="My Folder Assistant",
    font=("Segoe UI", 25, "bold")
)
title.pack(pady=(25, 15))

subtitle = ctk.CTkLabel(
    app,
    text="Manage your preferred folder",
    font=("Segoe UI", 13)
)
subtitle.pack(pady=5)

folder_button = ctk.CTkButton(
    app,
    text="Choose Folder",
    width=200,
    height=40,
    command=choose_folder
)
folder_button.pack(pady=20)

folder_label = ctk.CTkLabel(
    app,
    text=settings.get("folder") or "No folder selected",
    wraplength=440
)
folder_label.pack(pady=5)

startup_switch = ctk.CTkSwitch(
    app,
    text="Run when Windows starts",
    command=toggle_startup
)
startup_switch.pack(pady=20)

if settings.get("startup"):
    startup_switch.select()

about_button = ctk.CTkButton(
    app,
    text="About Us",
    width=130,
    command=show_about
)
about_button.pack(pady=10)

copyright_label = ctk.CTkLabel(
    app,
    text="© 2026 YOUR BRAND. All Rights Reserved.",
    font=("Segoe UI", 10),
    text_color="gray"
)
copyright_label.pack(side="bottom", pady=12)

app.after(500, choose_folder)

app.mainloop()
