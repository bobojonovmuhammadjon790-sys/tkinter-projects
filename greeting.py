import tkinter as tk

def greet():
    name = entry_name.get()
    age = entry_age.get()
    
    if name and age:
        label_result.config(
            text=f"Привет {name}! Тебе {age} лет 😊",
            fg="green"
        )
    else:
        label_result.config(
            text="Заполни все поля!",
            fg="red"
        )

root = tk.Tk()
root.title("Приветствие")
root.geometry("500x400")
root.resizable(False, False)

# Заголовок
label_title = tk.Label(
    root,
    text="Введите данные",
    font=("Arial", 16, "bold"),
    fg="blue"
)
label_title.pack(pady=20)

# Имя
label_name = tk.Label(root, text="Имя:", font=("Arial", 12))
label_name.pack()

entry_name = tk.Entry(root, font=("Arial", 14), width=25)
entry_name.pack(pady=5)

# Возраст
label_age = tk.Label(root, text="Возраст:", font=("Arial", 12))
label_age.pack()

entry_age = tk.Entry(root, font=("Arial", 14), width=25)
entry_age.pack(pady=5)

# Кнопка
button = tk.Button(
    root,
    text="Показать",
    bg="green",
    fg="white",
    font=("Arial", 12),
    command=greet
)
button.pack(pady=15)

# Результат
label_result = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)
label_result.pack(pady=20)

root.mainloop()
