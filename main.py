import tkinter as tk
from tkinter import messagebox

#Function Calculate
def calculate_discount():
    try:
        #get value from each field
        price= float(entry_price.get())
        discount_rate= float(entry_discount.get())
        quantity= int(entry_qty.get())

        #check input value
        if price < 0:
            messagebox.showerror("Invalid input", "Original Price Cannot be negative")
            return
        if discount_rate < 0 or discount_rate > 100:
            messagebox.showerror("Invalid input", "Discount must be between 0% and 100%")
            return
        if quantity <= 0:
            messagebox.showerror("Invalid input", "Quantity must be at least 1")
            return
        #math variable
        subtotal= price * quantity
        discount= subtotal * (discount_rate/100)
        final_price = subtotal-discount

        #config to show the result
        label_result.config(text=f"Final Price: Rp. {final_price:,.2f}", fg="#0047AB")
    except ValueError:
        messagebox.showerror("Invalid Input","Please enter valid numbers in all fields.")

#Function reset field
def reset_fields():
    #delete all value from all input field
    entry_price.delete(0, tk.END)
    entry_discount.delete(0, tk.END)
    entry_qty.delete(0, tk.END)

    label_result.config(text="Final Price: Rp. 0.00", fg="#0047AB")

    entry_price.focus()


#window app
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("450x450")
window.resizable(False, False)

#---- UI Section --------------
#field input original price
label_price = tk.Label(window, text="Input Original Price")
label_price.pack(pady=(20, 5))

entry_price = tk.Entry(window, width=40, font=("Arial", 10))
entry_price.pack(pady=(5,0), ipady=(5))

#field input discount
label_discount = tk.Label(window, text="Input Discount (%)")
label_discount.pack(pady=(20, 5))

entry_discount = tk.Entry(window, width=40, font=("Arial", 10))
entry_discount.pack(pady=(5,0), ipady=(5))

#field input Qty
label_qty = tk.Label(window, text="Input Quantity")
label_qty.pack(pady=(20, 5))

entry_qty = tk.Entry(window, width=40, font=("Arial", 10))
entry_qty.pack(pady=(5,0), ipady=(5))

#container button
button_container = tk.Frame(window)
button_container.pack(pady=22)

#Calculate Button
btn_calculate = tk.Button(button_container, text="Calculate", width=10, font=("Arial", 10), command=calculate_discount)
btn_calculate.pack(side="left", padx=6, ipady=4)

#Reset Button
btn_reset = tk.Button(button_container, text="Reset", width=10, font=("Arial", 10), command=reset_fields)
btn_reset.pack(side="left", padx=6, ipady=4)

#result
label_result = tk.Label(window, text="Final Price: Rp. 0.00", font=("Arial", 12, "bold"), fg="#0047AB")
label_result.pack(pady=10)

#---- End of UI Section --------------

#keep window stay open
window.mainloop()