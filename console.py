import threading
import datetime
import main
import bot
import tkinter as tk

def start_bot():
    if main.state["running"]:
        log("Deja lance", "warning")
        return

    thread = threading.Thread(
        target=bot.init,
        args=(main.state, log),
        daemon=True,
    )
    main.state["bot_thread"] = thread
    thread.start()


def continuer():
    main.state["continue_flag"] = True
    log("Continuer", "info")

def stop_bot():
    main.state["running"] = False
    log("Arrêt du bot...", "critical")

    driver = main.state["driver"]
    if driver:
        try:
            driver.quit()
            log("Chrome fermé", "success")
        except Exception as exc:
            log(f"Impossible de fermer Chrome : {exc}", "error")
        finally:
            main.state["driver"] = None


def toggle_theme(root, frame, log_area, theme_button, buttons):
    main.state["dark_mode"] = not main.state["dark_mode"]

    if main.state["dark_mode"]:
        theme_button.config(text="Mode clair")
        root.config(bg="#1e1e1e")
        frame.config(bg="#1e1e1e")
        log_area.config(bg="#1e1e1e", fg="white", insertbackground="white")

        for button in buttons:
            button.config(
                bg="#2b2b2b",
                fg="white",
                activebackground="#444",
                activeforeground="white",
            )
    else:
        theme_button.config(text="Mode sombre")
        root.config(bg="white")
        frame.config(bg="white")
        log_area.config(bg="white", fg="black", insertbackground="black")

        for button in buttons:
            button.config(
                bg="SystemButtonFace",
                fg="black",
                activebackground="SystemButtonFace",
                activeforeground="black",
            )

log_area = None
root = None

def switch_mode(btn_mode):
    if main.state["mode"] == "main_pc":
        main.state["mode"] = "secondary_pc"
        log("Mode changé en Secondary PC", "info")
        btn_mode.config(text="Main PC")
    else:
        main.state["mode"] = "main_pc"
        log("Mode changé en Main PC", "info")
        btn_mode.config(text="Secondary PC")

def log(msg, level="info"):
    if root is None or log_area is None:
        print(f"[{level}] {msg}")
        return

    def append():
        now = datetime.datetime.now().strftime("%H:%M:%S")
        log_area.insert(tk.END, f"[{now}] {msg}\n", level)
        log_area.see(tk.END)

    if threading.current_thread() is threading.main_thread():
        append()
    else:
        root.after(0, append)
