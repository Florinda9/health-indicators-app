import tkinter as tk

# Fonctions
def calcul_imc():
    try:
        poids = float(entry1.get().replace(",", "."))
        taille = float(entry2.get().replace(",", "."))
        imc = poids / (taille ** 2)

        if imc < 18.5:
            interpretation = "Maigreur"
        elif imc < 25:
            interpretation = "Normal"
        elif imc < 30:
            interpretation = "Surpoids"
        else:
            interpretation = "Obésité"

        result_label.config(text=f"IMC: {round(imc,2)} ({interpretation})")
    except:
        result_label.config(text="Entrée invalide")

def calcul_prevalence():
    try:
        cas = float(entry1.get().replace(",", "."))
        population = float(entry2.get().replace(",", "."))
        prevalence = (cas / population) * 100
        result_label.config(text=f"Prévalence: {round(prevalence,2)} %")
    except:
        result_label.config(text="Entrée invalide")

def calcul_incidence():
    try:
        nouveaux = float(entry1.get().replace(",", "."))
        population = float(entry2.get().replace(",", "."))
        incidence = (nouveaux / population) * 100
        result_label.config(text=f"Incidence: {round(incidence,2)} %")
    except:
        result_label.config(text="Entrée invalide")

def set_mode(mode):
    global current_mode
    current_mode = mode

    if mode == "imc":
        label1.config(text="Poids (kg)")
        label2.config(text="Taille (m)")
    elif mode == "prev":
        label1.config(text="Cas existants")
        label2.config(text="Population totale")
    elif mode == "inc":
        label1.config(text="Nouveaux cas")
        label2.config(text="Population à risque")

    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="")

def calculer():
    if current_mode == "imc":
        calcul_imc()
    elif current_mode == "prev":
        calcul_prevalence()
    elif current_mode == "inc":
        calcul_incidence()

def reset():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="")

# Fenêtre
root = tk.Tk()
root.title("Application Santé Publique")
root.geometry("350x350")

tk.Label(root, text="Application Santé Publique", font=("Arial", 14, "bold")).pack(pady=10)

current_mode = "imc"

# Boutons de choix
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="IMC", width=10, command=lambda: set_mode("imc")).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="Prévalence", width=10, command=lambda: set_mode("prev")).grid(row=0, column=1, padx=5)
tk.Button(frame_buttons, text="Incidence", width=10, command=lambda: set_mode("inc")).grid(row=0, column=2, padx=5)

# Champs
label1 = tk.Label(root, text="Poids (kg)")
label1.pack()
entry1 = tk.Entry(root)
entry1.pack()

label2 = tk.Label(root, text="Taille (m)")
label2.pack()
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Calculer", command=calculer).pack(pady=10)
tk.Button(root, text="Réinitialiser", command=reset).pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()