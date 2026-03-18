import tkinter as tk
import tkinter.font as tkFont
import requests

def get_weather():
    city = city_entry.get()

    try:
        geocode_url = "https://geocoding-api.open-meteo.com/v1/search?name=" + city
        geocode_response = requests.get(geocode_url)
        geocode_data = geocode_response.json()

        latitude = geocode_data["results"][0]["latitude"]
        longitude = geocode_data["results"][0]["longitude"]

        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
        weather_response = requests.get(weather_url)
        weather_data = weather_response.json()

        current_weather = weather_data["current_weather"]
        temperature = current_weather["temperature"]
        wind_speed = current_weather["windspeed"]
        weather_code = current_weather["weathercode"]

        weather_conditions = {
            0: "Senin",
            1: "Parțial noros",
            2: "Noros",
            3: "Acoperit",
            45: "Ceață",
            48: "Ceață înghețată",
            51: "Burniță ușoară",
            61: "Ploaie ușoară",
            71: "Ninsoare ușoară",
            95: "Furtună",
        }

        weather_description = weather_conditions.get(weather_code, "Condiții necunoscute")

        result_label.config(
            text=f"Vremea în {city}:\n"
                 f"Temperatură: {temperature}°C\n"
                 f"Viteza vântului: {wind_speed} km/h\n"
                 f"Condiții: {weather_description}",
            fg="darkgreen"
        )
    except Exception as e:
        result_label.config(text="Eroare: Nu s-a putut obține vremea.", fg="red")

# Interfață Tkinter
root = tk.Tk()
root.title("Aplicație Meteo")
root.geometry("400x300")
root.configure(bg="#f0f8ff")  # Fundal albastru deschis

# Fonturi personalizate
title_font = tkFont.Font(family="Arial", size=16, weight="bold")
label_font = tkFont.Font(family="Arial", size=12)
button_font = tkFont.Font(family="Arial", size=10, weight="bold")

# Eticheta titlu
title_label = tk.Label(root, text="Aplicație Meteo", bg="#f0f8ff", fg="darkblue", font=title_font)
title_label.pack(pady=10)

# Eticheta și câmpul de text pentru oraș
city_label = tk.Label(root, text="Introduceți orașul:", bg="#f0f8ff", fg="black", font=label_font)
city_label.pack()

city_entry = tk.Entry(root, font=label_font)
city_entry.pack(pady=5)

# Butonul de obținere a vremii
get_weather_button = tk.Button(root, text="Află Vremea", command=get_weather, bg="lightblue", fg="white", font=button_font)
get_weather_button.pack(pady=10)

# Eticheta pentru afișarea rezultatelor
result_label = tk.Label(root, text="", bg="#f0f8ff", fg="black", font=label_font, justify="left")
result_label.pack(pady=10)

root.mainloop()
