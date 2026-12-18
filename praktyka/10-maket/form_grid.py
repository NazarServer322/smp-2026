"""Робота 10: форма реєстрації через GRID.

Запуск:     python praktyka/10-maket/form_grid.py
Перевірка:  python praktyka/10-maket/perevir.py
"""
import tkinter as tk

vikno = tk.Tk()
vikno.title("Реєстрація — grid")

# Що має бути у формі (README, крок 2):
#   заголовок «Реєстрація»;
#   чотири підписи з полями: Імʼя, Пошта, Телефон, Пароль — поле пароля з show="•";
#   прапорець «Погоджуюсь з умовами»;
#   кнопки «Зареєструватись» і «Скасувати» — внизу праворуч.
# Тут — grid для заголовка, підписів, полів і прапорця. Кнопки можна зібрати у tk.Frame (усередині — будь-який менеджер).

tk.Label(vikno, text="Реєстрація", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=8)

tk.Label(vikno, text="Імʼя:").grid(row=1, column=0, sticky="e", padx=6, pady=3)
imia = tk.Entry(vikno, width=30)
imia.grid(row=1, column=1, sticky="ew", padx=6)

tk.Label(vikno, text="Пошта:").grid(row=2, column=0, sticky="e", padx=6, pady=3)
poshta = tk.Entry(vikno, width=30)
poshta.grid(row=2, column=1, sticky="ew", padx=6)

tk.Label(vikno, text="Телефон:").grid(row=3, column=0, sticky="e", padx=6, pady=3)
telefon = tk.Entry(vikno, width=30)
telefon.grid(row=3, column=1, sticky="ew", padx=6)

tk.Label(vikno, text="Пароль:").grid(row=4, column=0, sticky="e", padx=6, pady=3)
parol = tk.Entry(vikno, width=30, show="•")
parol.grid(row=4, column=1, sticky="ew", padx=6)

zgoda = tk.IntVar()
tk.Checkbutton(vikno, text="Погоджуюсь з умовами", variable=zgoda).grid(row=5, column=1, sticky="w", pady=4)

knopky = tk.Frame(vikno)
knopky.grid(row=6, column=0, columnspan=2, sticky="e", padx=6, pady=8)
tk.Button(knopky, text="Скасувати", command=vikno.destroy).pack(side="right", padx=3)
tk.Button(knopky, text="Зареєструватись").pack(side="right", padx=3)

vikno.columnconfigure(1, weight=1)

vikno.mainloop()
