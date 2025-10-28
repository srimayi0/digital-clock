from tkinter import *
from tkinter import ttk, messagebox
from time import strftime, sleep
from datetime import datetime, timedelta
import threading

# ------------------- WINDOW -------------------
win = Tk()
win.title("🕒 Digital Clock – Simplified Edition")
win.geometry("700x500")
win.resizable(False, False)
win.config(bg="white")

# ------------------- GLOBAL VARIABLES -------------------
running = False
countdown_active = False
stopwatch_running = False
stopwatch_counter = 0

# ------------------- CLOCK -------------------
def update_time():
    hr = strftime('%I')
    minute = strftime('%M')
    sec = strftime('%S')
    ampm = strftime('%p')
    date = strftime('%A, %d %B %Y')
    clock_label.config(text=f"{hr}:{minute}:{sec} {ampm}")
    date_label.config(text=date)
    clock_label.after(1000, update_time)

# ------------------- THEMES -------------------
def set_theme(theme):
    if theme == "Dark":
        win.config(bg="black")
        clock_label.config(bg="black", fg="lime")
        date_label.config(bg="black", fg="white")
    elif theme == "Light":
        win.config(bg="white")
        clock_label.config(bg="white", fg="black")
        date_label.config(bg="white", fg="gray20")

# ------------------- ALARM -------------------
def set_alarm():
    alarm_time = alarm_entry.get().strip()
    if not alarm_time:
        messagebox.showwarning("Warning", "Enter alarm time in HH:MM:SS AM/PM format!")
        return

    def check_alarm():
        while True:
            current = strftime("%I:%M:%S %p")
            if current == alarm_time:
                messagebox.showinfo("Alarm", "⏰ Wake up! It's time!")
                break
            sleep(1)
    t = threading.Thread(target=check_alarm)
    t.start()

# ------------------- STOPWATCH -------------------
def start_stopwatch():
    global stopwatch_running
    stopwatch_running = True
    run_stopwatch()

def stop_stopwatch():
    global stopwatch_running
    stopwatch_running = False

def reset_stopwatch():
    global stopwatch_counter
    stopwatch_counter = 0
    stopwatch_label.config(text="00:00:00")

def run_stopwatch():
    global stopwatch_counter
    if stopwatch_running:
        stopwatch_counter += 1
        time_str = str(timedelta(seconds=stopwatch_counter))
        stopwatch_label.config(text=time_str)
        stopwatch_label.after(1000, run_stopwatch)

# ------------------- COUNTDOWN -------------------
def start_countdown():
    global countdown_active
    countdown_active = True
    try:
        total_seconds = int(countdown_entry.get())
    except ValueError:
        messagebox.showwarning("Invalid", "Please enter time in seconds (numbers only).")
        return
    countdown_timer(total_seconds)

def countdown_timer(t):
    global countdown_active
    if countdown_active and t >= 0:
        mins, secs = divmod(t, 60)
        countdown_label.config(text=f"{mins:02}:{secs:02}")
        countdown_label.after(1000, countdown_timer, t-1)
    elif t < 0:
        messagebox.showinfo("Countdown", "⏳ Countdown Complete!")

def stop_countdown():
    global countdown_active
    countdown_active = False
    countdown_label.config(text="00:00")

# ------------------- UI TABS -------------------
tab_control = ttk.Notebook(win)

tab1 = Frame(tab_control)
tab2 = Frame(tab_control)
tab3 = Frame(tab_control)
tab4 = Frame(tab_control)

tab_control.add(tab1, text="Clock")
tab_control.add(tab2, text="Alarm")
tab_control.add(tab3, text="Stopwatch")
tab_control.add(tab4, text="Countdown")
tab_control.pack(expand=1, fill="both")

# ------------------- TAB 1: CLOCK -------------------
clock_label = Label(tab1, text="00:00:00", font=("Arial", 60, "bold"), bg="white", fg="black")
clock_label.pack(pady=50)
date_label = Label(tab1, text="", font=("Arial", 16), bg="white", fg="gray20")
date_label.pack()

Button(tab1, text="Dark Theme", command=lambda: set_theme("Dark")).pack(side=LEFT, padx=60, pady=10)
Button(tab1, text="Light Theme", command=lambda: set_theme("Light")).pack(side=RIGHT, padx=60, pady=10)

update_time()

# ------------------- TAB 2: ALARM -------------------
Label(tab2, text="Enter Alarm Time (HH:MM:SS AM/PM):", font=("Arial", 14)).pack(pady=20)
alarm_entry = Entry(tab2, font=("Arial", 14))
alarm_entry.pack(pady=10)
Button(tab2, text="Set Alarm", command=set_alarm).pack(pady=10)

# ------------------- TAB 3: STOPWATCH -------------------
stopwatch_label = Label(tab3, text="00:00:00", font=("Arial", 40))
stopwatch_label.pack(pady=50)
Button(tab3, text="Start", command=start_stopwatch).pack(side=LEFT, padx=40)
Button(tab3, text="Stop", command=stop_stopwatch).pack(side=LEFT, padx=40)
Button(tab3, text="Reset", command=reset_stopwatch).pack(side=LEFT, padx=40)

# ------------------- TAB 4: COUNTDOWN -------------------
Label(tab4, text="Enter Time in Seconds:", font=("Arial", 14)).pack(pady=20)
countdown_entry = Entry(tab4, font=("Arial", 14))
countdown_entry.pack(pady=10)
countdown_label = Label(tab4, text="00:00", font=("Arial", 40))
countdown_label.pack(pady=20)
Button(tab4, text="Start", command=start_countdown).pack(side=LEFT, padx=60)
Button(tab4, text="Stop", command=stop_countdown).pack(side=LEFT, padx=60)

# ------------------- MAIN LOOP -------------------
win.mainloop()
