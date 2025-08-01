import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# --------- إعداد رئيسي ---------
app = ctk.CTk()
app.title("To-Do List")
app.geometry("500x600")
app.resizable(False, False)

tasks = []  # قائمة المهام
filter_mode = "All"  # الفلترة الحالية

# --------- الوضع الليلي والنهاري ---------
def toggle_theme():
    mode = ctk.get_appearance_mode()
    new_mode = "Light" if mode == "Dark" else "Dark"
    ctk.set_appearance_mode(new_mode)

# --------- تحديث عرض المهام ---------
def refresh_tasks():
    for widget in task_frame.winfo_children():
        widget.destroy()

    for task in tasks:
        if filter_mode == "Completed" and not task["var"].get():
            continue
        elif filter_mode == "Uncompleted" and task["var"].get():
            continue

        frame = ctk.CTkFrame(task_frame)
        frame.pack(fill="x", padx=5, pady=3)

        checkbox = ctk.CTkCheckBox(
            master=frame,
            text=task["text"],
            variable=task["var"],
            onvalue=True,
            offvalue=False,
            command=refresh_tasks,
            font=("Changa", 16)
        )
        checkbox.pack(side="left", padx=10)

        edit_btn = ctk.CTkButton(
            master=frame,
            text="✏️",
            width=40,
            command=lambda t=task: edit_task(t)
        )
        edit_btn.pack(side="right", padx=5)

        del_btn = ctk.CTkButton(
            master=frame,
            text="🗑",
            width=40,
            fg_color="red",
            command=lambda t=task: delete_task(t)
        )
        del_btn.pack(side="right", padx=5)

# --------- إضافة مهمة ---------
def add_task():
    text = entry.get().strip()
    if text == "":
        messagebox.showwarning("تحذير", "اكتب مهمة أولاً.")
        return

    var = ctk.BooleanVar()
    task = {"text": text, "var": var}
    tasks.append(task)
    entry.delete(0, "end")
    refresh_tasks()

# --------- حذف ---------
def delete_task(task):
    tasks.remove(task)
    refresh_tasks()

# --------- تعديل ---------
def edit_task(task):
    new_text = entry.get().strip()
    if new_text == "":
        messagebox.showwarning("تحذير", "اكتب مهمة جديدة.")
        return
    task["text"] = new_text
    entry.delete(0, "end")
    refresh_tasks()

# --------- فلترة ---------
def set_filter(mode):
    global filter_mode
    filter_mode = mode
    refresh_tasks()

# --------- واجهة المستخدم ---------
entry = ctk.CTkEntry(app, placeholder_text="أدخل مهمة...", font=("Changa", 16))
entry.pack(padx=10, pady=10, fill="x")

add_btn = ctk.CTkButton(app, text="➕ إضافة", command=add_task, font=("Changa", 14))
add_btn.pack(padx=10, pady=5)

filter_frame = ctk.CTkFrame(app)
filter_frame.pack(pady=5)

ctk.CTkButton(filter_frame, text="الكل", command=lambda: set_filter("All"), width=90).pack(side="left", padx=5)
ctk.CTkButton(filter_frame, text="المكتملة ✅", command=lambda: set_filter("Completed"), width=90).pack(side="left", padx=5)
ctk.CTkButton(filter_frame, text="غير مكتملة ❌", command=lambda: set_filter("Uncompleted"), width=120).pack(side="left", padx=5)

toggle_theme_btn = ctk.CTkButton(app, text="🌓 تغيير الوضع", command=toggle_theme, font=("Changa", 14))
toggle_theme_btn.pack(pady=10)

task_frame = ctk.CTkScrollableFrame(app, height=400)
task_frame.pack(padx=10, pady=10, fill="both", expand=True)

app.mainloop()
