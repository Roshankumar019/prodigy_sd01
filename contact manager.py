import tkinter as tk
from tkinter import messagebox

def convert_temperature():
    try:
        temp = float(entry_temp.get())
        unit = var.get()

        if unit == "Celsius":
            fahrenheit = (temp * 9/5) + 32
            kelvin = temp + 273.15
            result = f"Fahrenheit: {fahrenheit:.2f} °F\nKelvin: {kelvin:.2f} K"
        elif unit == "Fahrenheit":
            celsius = (temp - 32) * 5/9
            kelvin = celsius + 273.15
            result = f"Celsius: {celsius:.2f} °C\nKelvin: {kelvin:.2f} K"
        elif unit == "Kelvin":
            celsius = temp - 273.15
            fahrenheit = (celsius * 9/5) + 32
            result = f"Celsius: {celsius:.2f} °C\nFahrenheit: {fahrenheit:.2f} °F"
        else:
            result = "Select a unit"

        label_result.config(text=result)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# GUI Window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x300")

# Entry Field
tk.Label(root, text="Enter Temperature:").pack(pady=5)
entry_temp = tk.Entry(root)
entry_temp.pack(pady=5)

# Dropdown Menu
var = tk.StringVar(value="Celsius")
tk.Label(root, text="Select Unit:").pack(pady=5)
dropdown = tk.OptionMenu(root, var, "Celsius", "Fahrenheit", "Kelvin")
dropdown.pack(pady=5)

# Convert Button
tk.Button(root, text="Convert", command=convert_temperature).pack(pady=10)

# Result Label
label_result = tk.Label(root, text="", font=("Arial", 12))
label_result.pack(pady=10)

# Run App
root.mainloop()
