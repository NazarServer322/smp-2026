"""Робота 10: форма реєстрації через PLACE.

Запуск:     python praktyka/10-maket/form_place.py
Перевірка:  python praktyka/10-maket/perevir.py
"""
import tkinter as tk

vikno = tk.Tk()
vikno.title("Реєстрація — place")
vikno.geometry("380x300")

# Що має бути у формі (README, крок 2):
#   заголовок «Реєстрація»;
#   чотири підписи з полями: Імʼя, Пошта, Телефон, Пароль — поле пароля з show="•";
#   прапорець «Погоджуюсь з умовами»;
#   кнопки «Зареєструватись» і «Скасувати» — внизу праворуч.
# Тут — ЛИШЕ place: x, y у пікселях (або relx, rely). Розмір вікна задайте явно, як нижче.

tk.Label(vikno, text="Реєстрація", font=("Arial", 14, "bold")).place(x=140, y=10)

tk.Label(vikno, text="Імʼя:").place(x=20, y=55)
imia = tk.Entry(vikno, width=30)
imia.place(x=100, y=55)

tk.Label(vikno, text="Пошта:").place(x=20, y=85)
poshta = tk.Entry(vikno, width=30)
poshta.place(x=100, y=85)

tk.Label(vikno, text="Телефон:").place(x=20, y=115)
telefon = tk.Entry(vikno, width=30)
telefon.place(x=100, y=115)

tk.Label(vikno, text="Пароль:").place(x=20, y=145)
parol = tk.Entry(vikno, width=30, show="•")
parol.place(x=100, y=145)

zgoda = tk.IntVar()
tk.Checkbutton(vikno, text="Погоджуюсь з умовами", variable=zgoda).place(x=96, y=180)

tk.Button(vikno, text="Зареєструватись").place(x=115, y=225)
tk.Button(vikno, text="Скасувати", command=vikno.destroy).place(x=275, y=225)


vikno.mainloop()
