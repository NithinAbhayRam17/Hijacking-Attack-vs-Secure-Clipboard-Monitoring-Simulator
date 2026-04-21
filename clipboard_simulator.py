import tkinter as tk
from tkinter import scrolledtext
import matplotlib.pyplot as plt

# Optional sound (Windows)
try:
    import winsound
except:
    winsound = None

# -----------------------------
# Global Variables
# -----------------------------
clipboard_data = ""
attack_enabled = False
attack_blocked = False
defense_enabled = False

total_copies = 0
attack_count = 0
detection_count = 0

# -----------------------------
# Functions
# -----------------------------
def toggle_attack():
    global attack_enabled

    if attack_blocked:
        log("⛔ Attack is BLOCKED. Cannot enable.")
        return

    attack_enabled = not attack_enabled
    
    if attack_enabled:
        attack_status.config(text="● ATTACK MODE ACTIVE", fg="#ef4444")
        status_indicator.config(bg="#ef4444")
        log("⚠ Clipboard Hijacking Attack Enabled")
    else:
        attack_status.config(text="● SYSTEM SECURE", fg="#22c55e")
        status_indicator.config(bg="#22c55e")
        log("✅ System Secure")

def block_attack():
    global attack_enabled, attack_blocked

    attack_enabled = False
    attack_blocked = True

    attack_status.config(text="● ATTACK BLOCKED", fg="#3b82f6")
    status_indicator.config(bg="#3b82f6")

    log("🛡 Attack Blocked by Defense System")

def toggle_defense():
    global defense_enabled

    defense_enabled = not defense_enabled

    if defense_enabled:
        log("🧠 Defense Mode Enabled (AI Detection ON)")
    else:
        log("❌ Defense Mode Disabled")

def detect_attack(text):
    if text.startswith("HACKED_"):
        return True
    if text[::-1].startswith("DEKCAH_"):
        return True
    return False

def copy_text():
    global clipboard_data, total_copies, attack_count
    
    original = input_box.get()
    clipboard_data = original
    total_copies += 1
    
    log(f"📋 Copied: {original}")
    
    if attack_enabled and not attack_blocked:
        hijacked = "HACKED_" + original[::-1]
        clipboard_data = hijacked
        attack_count += 1
        log(f"🚨 Hijacked → {hijacked}")
    
    update_stats()

def paste_text():
    global detection_count
    
    pasted_box.delete(0, tk.END)
    pasted_box.insert(0, clipboard_data)
    
    log(f"📥 Pasted: {clipboard_data}")
    
    # AI Detection
    if detect_attack(clipboard_data):
        detection_count += 1
        log("⚠ AI Defense Detected Clipboard Attack!")

        if defense_enabled:
            block_attack()
            log("🛡 AI Automatically Blocked the Attack")

        if winsound:
            try:
                winsound.Beep(1200, 400)
            except:
                pass
    else:
        log("✅ Clipboard Safe")
    
    update_stats()

def reset_stats():
    global total_copies, attack_count, detection_count, attack_blocked
    total_copies = 0
    attack_count = 0
    detection_count = 0
    attack_blocked = False

    update_stats()
    log("🔄 Stats Reset")

def show_graph():
    labels = ["Safe", "Attacks"]
    values = [total_copies - attack_count, attack_count]
    
    plt.figure()
    plt.bar(labels, values)
    plt.title("Clipboard Activity")
    plt.show()

def clear_logs():
    log_box.delete(1.0, tk.END)

def update_stats():
    stats_label.config(
        text=f"Copies: {total_copies}   |   Attacks: {attack_count}   |   Alerts: {detection_count}"
    )

def log(msg):
    log_box.insert(tk.END, msg + "\n")
    log_box.yview(tk.END)

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Cyber Range - Clipboard Defense Lab")
root.geometry("800x620")
root.configure(bg="#020617")

title = tk.Label(root, text="Clipboard Attack vs Defense Simulator",
                 font=("Segoe UI", 18, "bold"),
                 fg="#38bdf8", bg="#020617")
title.pack(pady=10)

# Status Indicator
status_indicator = tk.Label(root, bg="#22c55e", width=2, height=1)
status_indicator.place(x=20, y=20)

# Status Text
attack_status = tk.Label(root, text="● SYSTEM SECURE",
                         font=("Segoe UI", 12, "bold"),
                         fg="#22c55e", bg="#020617")
attack_status.pack()

# Stats Frame
stats_frame = tk.Frame(root, bg="#111827", bd=2, relief="ridge")
stats_frame.pack(pady=10, padx=20, fill="x")

stats_label = tk.Label(stats_frame,
    text="Copies: 0 | Attacks: 0 | Alerts: 0",
    font=("Consolas", 12, "bold"),
    fg="#facc15", bg="#111827")
stats_label.pack(pady=8)

# Input Section
input_frame = tk.Frame(root, bg="#020617")
input_frame.pack(pady=5)

tk.Label(input_frame, text="Enter Text:",
         font=("Segoe UI", 11),
         fg="white", bg="#020617").pack()

input_box = tk.Entry(input_frame, width=50, font=("Consolas", 11))
input_box.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#020617")
btn_frame.pack(pady=10)

def styled_btn(text, cmd, color):
    return tk.Button(btn_frame, text=text, command=cmd,
                     bg=color, fg="white", width=14,
                     font=("Segoe UI", 10, "bold"),
                     relief="flat")

styled_btn("Copy", copy_text, "#2563eb").grid(row=0, column=0, padx=6)
styled_btn("Paste", paste_text, "#7c3aed").grid(row=0, column=1, padx=6)
styled_btn("Toggle Attack", toggle_attack, "#f97316").grid(row=0, column=2, padx=6)
styled_btn("Block Attack", block_attack, "#3b82f6").grid(row=0, column=3, padx=6)

styled_btn("Defense Mode", toggle_defense, "#14b8a6").grid(row=1, column=2, padx=6, pady=6)

styled_btn("Reset", reset_stats, "#111827").grid(row=0, column=4, padx=6)
styled_btn("Graph", show_graph, "#16a34a").grid(row=0, column=5, padx=6)
styled_btn("Clear Logs", clear_logs, "#dc2626").grid(row=0, column=6, padx=6)

# Output
tk.Label(root, text="Pasted Output:",
         font=("Segoe UI", 11),
         fg="white", bg="#020617").pack()

pasted_box = tk.Entry(root, width=50, font=("Consolas", 11))
pasted_box.pack(pady=5)

# Logs Section
log_frame = tk.Frame(root, bg="#111827", bd=2, relief="ridge")
log_frame.pack(pady=10, padx=20, fill="both", expand=True)

tk.Label(log_frame, text="Activity Logs",
         font=("Segoe UI", 12, "bold"),
         fg="#22c55e", bg="#111827").pack()

log_box = scrolledtext.ScrolledText(log_frame,
                                    font=("Consolas", 10),
                                    bg="#020617", fg="#e5e7eb")
log_box.pack(fill="both", expand=True, padx=5, pady=5)

root.mainloop()
