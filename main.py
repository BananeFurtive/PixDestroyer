import tkinter as tk
import datetime
import console

state = {
    "running": False,
    "continue_flag": False,
    "bot_thread": None,
    "driver": None,
    "dark_mode": False,
    "first_copy": True,
    "mode": "main_pc",
}

import threading


if __name__ == "__main__":
    import ui

    root = ui.root
    log_area = ui.log_area
    ui.log_area.tag_configure("info", foreground="blue")
    ui.log_area.tag_configure("success", foreground="green")
    ui.log_area.tag_configure("warning", foreground="orange")
    ui.log_area.tag_configure("error", foreground="red")
    ui.log_area.tag_configure("debug", foreground="pink")
    ui.log_area.tag_configure("critical", foreground="white", background="red")
    ui.start()
