#!/usr/bin/env python3

import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import sys

def extract_sequences(pfam_id, input_file, output_file):
    with open(input_file, 'r') as f_in, open(output_file, 'w') as f_out:
        inside_sequence = False
        for line in f_in:
            line = line.strip()
            if line.startswith('>'):
                if pfam_id in line:
                    inside_sequence = True
                    f_out.write(f"{line}\n")
                else:
                    inside_sequence = False
            elif inside_sequence:
                f_out.write(f"{line}\n")

def run_extraction():
    pfam_id = pfam_id_entry.get().strip()
    input_file = filedialog.askopenfilename(title="Select input file")
    if not input_file:
        return
    
    output_file = f"PFAM{pfam_id}.fa"
    
    try:
        extract_sequences(pfam_id, input_file, output_file)
        messagebox.showinfo("Sucesso", f"Output file saved as {output_file}")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

# Criando a janela principal
root = tk.Tk()
root.title("Select PFAM Sequences")

# Adicionando widgets
tk.Label(root, text="PFAM Code:").grid(row=0, column=0, padx=10, pady=100)
pfam_id_entry = tk.Entry(root)
pfam_id_entry.grid(row=0, column=1, padx=100, pady=100)

extract_button = tk.Button(root, text="Select Sequences", command=run_extraction)
extract_button.grid(row=1, column=0, columnspan=2, pady=10)

# Executando a aplicação
root.mainloop()
