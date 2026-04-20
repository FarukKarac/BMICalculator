import tkinter as tk

#window
root = tk.Tk()
root.title("BMI Calculator")
root.minsize(250,250)
root.config(padx=10, pady=10)


def calculate_bmi_category(bmi_value):
    if bmi_value < 18.5:
        return "underweight"
    elif 18.5 <= bmi_value <= 24.9:
        return "healthy weight"
    elif 25.0 <= bmi_value <= 29.9:
        return "overweight"
    elif 30.0 <= bmi_value <= 34.9:
        return "obese class 1"
    elif 35.0 <= bmi_value <= 39.9:
        return "obese class 2"
    else:
        return "obese class 3"


def add_numbers():
    weight_text = weight_entry.get().strip()
    height_text = height_entry.get().strip()

    if not weight_text or not height_text:
        result_label.config(text="Enter both weight and height!")
        return

    try:
        weight = float(weight_text)
        height = float(height_text)

        result = weight / (height / 100) ** 2
        status = calculate_bmi_category(result)

        result_label.config(text=f"Your BMI is {result:.1f}. You are {status}.")

    except ValueError:
        result_label.config(text="Please enter valid numbers!")

#weightlabel
weight_label = tk.Label(root, text="Enter Your Weight (kg)", font=('Calibri',11, "bold"))
weight_label.config(padx=10, pady=10)
weight_label.pack()

#weightentry
weight_entry= tk.Entry(root, width=15)
weight_entry.focus()
weight_entry.pack()

#heightlabel
height_label = tk.Label(root, text="Enter Your Height (cm)", font=('Calibri',11, "bold"))
height_label.config(padx=10, pady=10)
height_label.pack()

#heightentry
height_entry= tk.Entry(width=15)
height_entry.focus()
height_entry.pack()

#button
bmi_button = tk.Button(root, text="Calculate", font=('Calibri',11, "bold"), command=add_numbers)
bmi_button.config(padx=15, pady=5)
bmi_button.pack(padx=10, pady=15)

#resultlabel
result_label = tk.Label(root, text="", font=('Calibri',11, "bold"))
result_label.pack()

root.mainloop()