import tkinter as tk
from tkinter import messagebox
import requests
from PIL import ImageTk, Image
from io import BytesIO

API_KEY = "388d609d147a516c199a9019c347b4d8"
URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather():
    city = entry.get().strip()
    params = {"q": city, "appid": API_KEY, "units": "metric", "lang": "ru"}

    try:
        data = requests.get(URL, params=params).json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        icon = data["weather"][0]["icon"]

        label.config(text=f"{temp}°C, {desc.capitalize()}")

        img_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
        img_data = requests.get(img_url).content

        root.photo = ImageTk.PhotoImage(Image.open(BytesIO(img_data)))
        icon_label.config(image=root.photo)

    except Exception:
        messagebox.showerror("Ошибка", "Город не найден или нет сети")


root = tk.Tk()
root.title("Погода")
root.geometry("250x250")

entry = tk.Entry(root)
entry.pack(pady=10)
entry.insert(0, "Moscow")

tk.Button(root, text="Показать погоду", command=get_weather).pack()

label = tk.Label(root, font=("Arial", 12))
label.pack(pady=10)

icon_label = tk.Label(root)
icon_label.pack()

root.mainloop()
