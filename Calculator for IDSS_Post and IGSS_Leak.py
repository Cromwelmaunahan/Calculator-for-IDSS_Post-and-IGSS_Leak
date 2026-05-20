import tkinter as tk
from tkinter import ttk

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IDSS_Post and IGSS_Leak USL Calculator")
        self.root.geometry("600x600")
        
        # Technology formulas
        self.formulas = {
            "SFET5 40V (NL)": {
            "idss": lambda aa: 3*aa + 5 + 5,
            "igss": lambda aa: 3*aa + 2 + 5,
            "formula_idss": "3nA*AA + 5nA + 5nA",
            "formula_igss": "3nA*AA + 2nA + 5nA"
            },
            "SFET5 40V (LL)": {
            "idss": lambda aa: 6*aa + 9 + 5,
            "igss": lambda aa: 2*aa + 1 + 5,
            "formula_idss": "6nA*AA + 9nA + 5nA",
            "formula_igss": "2nA*AA + 1nA + 5nA"
            },
            "SFET5 60V": {
            "idss": lambda aa: 4.312*aa - 2.4918 + 5,
            "igss": lambda aa: 2.408*aa - 1.0897 + 5,
            "formula_idss": "4.312nA*AA - 2.4918nA + 5nA",
            "formula_igss": "2.408nA*AA - 1.0897nA + 5nA"
            },
            "SFET5 80V": {
            "idss": lambda aa: 2.7179*aa - 2.2712 + 5,
            "igss": lambda aa: 0.5506*aa + 2.8509 + 5,
            "formula_idss": "2.7179nA*AA - 2.2712nA + 5nA",
            "formula_igss": "0.5506nA*AA + 2.8509nA + 5nA"
            },
            "SFET5 100V": {
            "idss": lambda aa: 4.3806*aa + 4.9822 + 5,
            "igss": lambda aa: 0.4556*aa + 0.8586 + 5,
            "formula_idss": "4.3806nA*AA + 4.9822nA + 5nA",
            "formula_igss": "0.4556nA*AA + 0.8586nA + 5nA"
            },
            "AFET6 40V (NL)": {
            "idss": lambda aa: 6.2191*aa + 9.3707 + 5,
            "igss": lambda aa: 2.496*aa + 0.3408 + 5,
            "formula_idss": "6.2191nA*AA + 9.3707nA + 5nA",
            "formula_igss": "2.496nA*AA + 0.3408nA + 5nA"
            },
            "AFET6 40V (LL)": {
            "idss": lambda aa: 3.637*aa + 9.3707 + 5,
            "igss": lambda aa: 1.4075*aa + 0.8077 + 5,
            "formula_idss": "3.637nA*AA + 9.3707nA + 5nA",
            "formula_igss": "1.4075nA*AA + 0.8077nA + 5nA"
            },
            "AFET7 40V (NL)": {
            "idss": lambda aa: 3*aa + 12,
            "igss": lambda aa: 2.9*aa + 1,
            "formula_idss": "3nA*AA + 12nA",
            "formula_igss": "2.9nA*AA + 1nA"
            },
            "AFET7 40V (LL)": {
            "idss": lambda aa: 3*aa + 12,
            "igss": lambda aa: 2*aa + 2,
            "formula_idss": "3nA*AA + 12nA",
            "formula_igss": "2nA*AA + 2nA"
            },
            "AFET7 80V (NL)": {
            "idss": lambda aa: 4*aa + 5,
            "igss": lambda aa: 0.7*aa + 1 + 5,
            "formula_idss": "4nA*AA + 5nA",
            "formula_igss": "0.7nA*AA + 1nA + 5nA"
            },
            "AFET7 80V (LL)": {
            "idss": lambda aa: 3*aa + 0.6 + 5,
            "igss": lambda aa: 0.4*aa + 1 + 5,
            "formula_idss": "3nA*AA + 0.6nA + 5nA",
            "formula_igss": "0.4nA*AA + 1nA + 5nA"
            },
            "AFET7 100V (NL)": {
            "idss": lambda aa: 4*aa + 5 + 10,
            "igss": lambda aa: 0.7*aa + 1 + 5,
            "formula_idss": "4nA*AA + 5nA + 10nA",
            "formula_igss": "0.7nA*AA + 1nA + 5nA"
            },
            "AFET7 100V (LL)": {
            "idss": lambda aa: 3*aa + 7 + 10,
            "igss": lambda aa: 0.2*aa + 1 + 5,
            "formula_idss": "3nA*AA + 7nA + 10nA",
            "formula_igss": "0.2nA*AA + 1nA + 5nA"
            }
        }
        self.setup_ui()
        self.calculate()
    
    def setup_ui(self):
        # Technology selection
        ttk.Label(self.root, text="Technology:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        default_tech = next(iter(self.formulas))
        self.tech_var = tk.StringVar(value=default_tech)
        self.tech_combo = ttk.Combobox(self.root, textvariable=self.tech_var, 
                                        values=list(self.formulas.keys()), state="readonly", width=30)
        self.tech_combo.grid(row=0, column=1, columnspan=2, padx=10, pady=10)
        self.tech_combo.bind("<<ComboboxSelected>>", lambda _: self.calculate())
        
        # AA input
        ttk.Label(self.root, text="AA:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.aa_var = tk.StringVar()
        self.aa_entry = ttk.Entry(self.root, textvariable=self.aa_var, width=20)
        self.aa_entry.grid(row=1, column=1, padx=10, pady=10)
        ttk.Label(self.root, text="mm²").grid(row=1, column=2, sticky="w")
        self.aa_entry.bind("<KeyRelease>", lambda _: self.calculate())
        
        # Calculated Results Section
        ttk.Label(self.root, text="Calculated Results:", font=("Arial", 10, "bold")).grid(row=2, column=0, columnspan=3, padx=10, pady=(15, 5), sticky="w")
        
        ttk.Label(self.root, text="IDSS_Post USL (nA):").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.idss_result = ttk.Label(self.root, text="0.00", foreground="blue", font=("Arial", 10, "bold"))
        self.idss_result.grid(row=3, column=1, columnspan=2, padx=10, pady=5, sticky="w")
        
        ttk.Label(self.root, text="IGSS_Leak USL (nA):").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.igss_result = ttk.Label(self.root, text="0.00", foreground="blue", font=("Arial", 10, "bold"))
        self.igss_result.grid(row=4, column=1, columnspan=2, padx=10, pady=5, sticky="w")
        
        # Formulas display
        ttk.Label(self.root, text="Formulas:", font=("Arial", 10, "bold")).grid(row=5, column=0, columnspan=3, padx=10, pady=(15, 5), sticky="w")
        
        self.formula_text = tk.Text(self.root, height=6, width=70, state="disabled")
        self.formula_text.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

        # Footer note
        ttk.Label(
            self.root,
            text="Creator: Maunahan Cromwel Miranda (ATV MOS D TE)",
            foreground="gray"
        ).grid(row=7, column=0, columnspan=3, padx=10, pady=(5, 10), sticky="w")
    
    def calculate(self):
        try:
            tech = self.tech_var.get()
            aa = float(self.aa_var.get()) if self.aa_var.get() else 0

            if tech not in self.formulas:
                return
            
            formulas = self.formulas[tech]
            idss = formulas["idss"](aa)
            igss = formulas["igss"](aa)
            
            self.idss_result.config(text=f"{idss:.4f}")
            self.igss_result.config(text=f"{igss:.4f}")
            
            # Update formula display
            self.formula_text.config(state="normal")
            self.formula_text.delete(1.0, tk.END)
            formula_text = f"IDSS_Post USL = {formulas['formula_idss']}\n\n"
            formula_text += f"IGSS_Leak USL = {formulas['formula_igss']}"
            self.formula_text.insert(1.0, formula_text)
            self.formula_text.config(state="disabled")
        except ValueError:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
