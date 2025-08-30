import tkinter as tk
from tkinter import messagebox

def Calcular_temps():
    if (tbcelsius.get() or tbFahrenheit.get() or tbKelvin.get()):
        try:
            print("Calculando Temperatura")
            if (tbcelsius.get()):
                print("Calculando desde Celsius")
                Ce = float(tbcelsius.get())
                Fa = (Ce * 9/5) + 32
                tbFahrenheit.delete(0, tk.END)
                tbFahrenheit.insert(0, str(round(Fa, 2)))
                Ke = Ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(Ke, 2)))
            elif (tbFahrenheit.get()):
                print("Calculando desde Fahrenheit")
                Fa = float(tbFahrenheit.get())
                Fa = Fa + Fa
            elif (tbKelvin.get()):
                print("Calculando desde Kelvin")
        except ValueError:
            messagebox.showerror(title="Error", message="Los contadores estan vacios")
    else:
        messagebox.showwarning(title="Advertencia", message="Tipos de datos impopatibles")

def Limpiar():
    tbcelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo(title="Limpiar", message="Se esta borrando los valores")

ventana = tk.Tk()
ventana.title("Consor Basico de temperatura")

ibcelsius = tk.Label(ventana, text="Celsius ")
ibcelsius.grid(row=0, column=0, padx=10, pady=10)

ibFahrenheit = tk.Label(ventana, text="Fahrenheit ")
ibFahrenheit.grid(row=1, column=0, padx=10, pady=10)

ibKelvin = tk.Label(ventana, text="Kelvin ")
ibKelvin.grid(row=2, column=0, padx=10, pady=10)

tbcelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbcelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

btnCalcular = tk.Button(ventana, text="Calcular", command=Calcular_temps)
btnLimpiar = tk.Button(ventana, text="Limpiar", command=Limpiar)
btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, padx=10, pady=10)
btnSalir = tk.Button(ventana, text="salir", command=ventana.quit)
btnSalir.grid(row=4, column=1, padx=10, pady=10)

ventana.mainloop()