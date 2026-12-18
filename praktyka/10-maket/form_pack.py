"""Робота 10: форма реєстрації через PACK.

Запуск:     python praktyka/10-maket/form_pack.py
Перевірка:  python praktyka/10-maket/perevir.py
"""
import tkinter as tk

vikno = tk.Tk()
vikno.title("Реєстрація — pack")

# Що має бути у формі (README, крок 2):
#   заголовок «Реєстрація»;
#   чотири підписи з полями: Імʼя, Пошта, Телефон, Пароль — поле пароля з show="•";
#   прапорець «Погоджуюсь з умовами»;
#   кнопки «Зареєструватись» і «Скасувати» — внизу праворуч.
# Тут — ЛИШЕ pack. Рядок «підпис + поле» зручно зробити окремою tk.Frame, усередині — теж pack.

tk.Label(vikno, text="Реєстрація", font=("Arial", 14, "bold")).pack(pady=8)

ryadok = tk.Frame(vikno)
ryadok.pack(fill="x", padx=10, pady=2)
tk.Label(ryadok, text="Імʼя:", width=10, anchor="e").pack(side="left")
imia = tk.Entry(ryadok, width=30)
imia.pack(side="left", fill="x", expand=True)

ryadok = tk.Frame(vikno)
ryadok.pack(fill="x", padx=10, pady=2)
tk.Label(ryadok, text="Пошта:", width=10, anchor="e").pack(side="left")
poshta = tk.Entry(ryadok, width=30)
poshta.pack(side="left", fill="x", expand=True)

ryadok = tk.Frame(vikno)
ryadok.pack(fill="x", padx=10, pady=2)
tk.Label(ryadok, text="Телефон:", width=10, anchor="e").pack(side="left")
telefon = tk.Entry(ryadok, width=30)
telefon.pack(side="left", fill="x", expand=True)

ryadok = tk.Frame(vikno)
ryadok.pack(fill="x", padx=10, pady=2)
tk.Label(ryadok, text="Пароль:", width=10, anchor="e").pack(side="left")
parol = tk.Entry(ryadok, width=30, show="•")
parol.pack(side="left", fill="x", expand=True)

zgoda = tk.IntVar()
tk.Checkbutton(vikno, text="Погоджуюсь з умовами", variable=zgoda).pack(pady=4)

knopky = tk.Frame(vikno)
knopky.pack(fill="x", padx=10, pady=8)
tk.Button(knopky, text="Скасувати", command=vikno.destroy).pack(side="right", padx=3)
tk.Button(knopky, text="Зареєструватись").pack(side="right", padx=3)

vikno.mainloop()
