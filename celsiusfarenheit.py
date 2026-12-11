import tkinter as tk
janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("300x400")

visor = tk.Entry(janela, font=("Arial", 24), justify="right")
visor.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
tk.Label(janela, text="Digite a temperatura em Celsius ou em Fahrenheit e clique no botão para converter:", font=("Arial", 14), wraplength=280).grid(row=1, column=0, columnspan=4, padx=10, pady=10)

def converter_para_fahrenheit():
    valor = visor.get()
    if valor == "":
        visor.insert("end", "insira um valor.")
        return

    fahrenheit = (float(visor.get()) * 9/5) + 32
    visor.delete(0, "end")
    visor.insert("end", fahrenheit)
botao_converter_para_fahrenheit = tk.Button(janela, text="Converter para Fahrenheit", command=lambda: converter_para_fahrenheit())
botao_converter_para_fahrenheit.grid(row=2, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

def converter_para_celsius():
    valor = visor.get()
    if valor == "":
        visor.insert("end", "insira um valor.")
        return
    celsius = (float(visor.get()) - 32) * 5/9
    visor.delete(0, "end")
    visor.insert("end", celsius)
botao_converter_para_celsius = tk.Button(janela, text="Converter para Celsius", command=lambda: converter_para_celsius())
botao_converter_para_celsius.grid(row=3, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

for linha in range(1, 5):
    janela.rowconfigure(linha, weight=1)
for coluna in range(4):
    janela.columnconfigure(coluna, weight=1)

janela.mainloop()