import tkinter as tk

#window app
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("450x450")
window.resizable(False, False)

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

#Tombol Calculate
btn_calculate = tk.Button(window, text="Calculate", width=20, font=("Arial", 11))
btn_calculate.pack(pady=(20, 10))

#result
label_result = tk.Label(window, text="Final Price: Rp. 0.00", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

#keep window stay open
window.mainloop()