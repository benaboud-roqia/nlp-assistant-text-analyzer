import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from nlp_assistant import summarize, extract_keywords, reformulate, similarity

# --------------------------
# Couleurs & style
# --------------------------
BG = "#1e1e2e"
PANEL = "#2a2a3e"
ACCENT = "#7c6af7"
TEXT_COLOR = "#cdd6f4"
ENTRY_BG = "#313244"
BTN_FG = "#ffffff"

def styled_btn(parent, text, command):
    return tk.Button(parent, text=text, command=command,
                     bg=ACCENT, fg=BTN_FG, font=("Segoe UI", 10, "bold"),
                     relief="flat", padx=12, pady=6, cursor="hand2",
                     activebackground="#6a5acd", activeforeground="white")

def label(parent, text, size=10, bold=False):
    weight = "bold" if bold else "normal"
    return tk.Label(parent, text=text, bg=PANEL, fg=TEXT_COLOR,
                    font=("Segoe UI", size, weight))

def text_area(parent, height=6):
    t = scrolledtext.ScrolledText(parent, height=height, wrap=tk.WORD,
                                  bg=ENTRY_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR,
                                  font=("Consolas", 10), relief="flat", padx=8, pady=8)
    return t

def result_box(parent, height=4):
    t = scrolledtext.ScrolledText(parent, height=height, wrap=tk.WORD,
                                  bg="#1a1a2e", fg="#a6e3a1", insertbackground=TEXT_COLOR,
                                  font=("Consolas", 10), relief="flat", padx=8, pady=8,
                                  state="disabled")
    return t

def set_result(box, text):
    box.config(state="normal")
    box.delete("1.0", tk.END)
    box.insert(tk.END, text)
    box.config(state="disabled")

# --------------------------
# Onglet Résumé
# --------------------------
def build_summarize_tab(tab):
    label(tab, "Texte à résumer :", bold=True).pack(anchor="w", padx=16, pady=(16,4))
    inp = text_area(tab, height=7)
    inp.pack(fill="x", padx=16)

    frame = tk.Frame(tab, bg=PANEL)
    frame.pack(fill="x", padx=16, pady=8)
    label(frame, "Nombre de phrases (k) :").pack(side="left")
    k_var = tk.IntVar(value=2)
    tk.Spinbox(frame, from_=1, to=20, textvariable=k_var, width=4,
               bg=ENTRY_BG, fg=TEXT_COLOR, buttonbackground=ACCENT,
               font=("Segoe UI", 10), relief="flat").pack(side="left", padx=8)

    out = result_box(tab, height=4)

    def run():
        txt = inp.get("1.0", tk.END).strip()
        if not txt:
            messagebox.showwarning("Attention", "Entrez un texte.")
            return
        try:
            res = summarize(txt, k_var.get())
            set_result(out, res)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    styled_btn(tab, "Résumer", run).pack(pady=4)
    label(tab, "Résultat :", bold=True).pack(anchor="w", padx=16, pady=(8,4))
    out.pack(fill="x", padx=16, pady=(0,16))

# --------------------------
# Onglet Mots-clés
# --------------------------
def build_keywords_tab(tab):
    label(tab, "Texte :", bold=True).pack(anchor="w", padx=16, pady=(16,4))
    inp = text_area(tab, height=7)
    inp.pack(fill="x", padx=16)

    frame = tk.Frame(tab, bg=PANEL)
    frame.pack(fill="x", padx=16, pady=8)
    label(frame, "Nombre de mots-clés (n) :").pack(side="left")
    n_var = tk.IntVar(value=5)
    tk.Spinbox(frame, from_=1, to=20, textvariable=n_var, width=4,
               bg=ENTRY_BG, fg=TEXT_COLOR, buttonbackground=ACCENT,
               font=("Segoe UI", 10), relief="flat").pack(side="left", padx=8)

    out = result_box(tab, height=3)

    def run():
        txt = inp.get("1.0", tk.END).strip()
        if not txt:
            messagebox.showwarning("Attention", "Entrez un texte.")
            return
        try:
            keywords = extract_keywords(txt, n_var.get())
            set_result(out, ", ".join(keywords))
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    styled_btn(tab, "Extraire", run).pack(pady=4)
    label(tab, "Mots-clés :", bold=True).pack(anchor="w", padx=16, pady=(8,4))
    out.pack(fill="x", padx=16, pady=(0,16))

# --------------------------
# Onglet Reformulation
# --------------------------
def build_reformulate_tab(tab):
    label(tab, "Phrase à reformuler :", bold=True).pack(anchor="w", padx=16, pady=(16,4))
    inp = text_area(tab, height=4)
    inp.pack(fill="x", padx=16)

    out = result_box(tab, height=4)

    def run():
        txt = inp.get("1.0", tk.END).strip()
        if not txt:
            messagebox.showwarning("Attention", "Entrez une phrase.")
            return
        try:
            res = reformulate(txt)
            set_result(out, res)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    styled_btn(tab, "Reformuler", run).pack(pady=12)
    label(tab, "Résultat :", bold=True).pack(anchor="w", padx=16, pady=(4,4))
    out.pack(fill="x", padx=16, pady=(0,16))

# --------------------------
# Onglet Similarité
# --------------------------
def build_similarity_tab(tab):
    label(tab, "Texte 1 :", bold=True).pack(anchor="w", padx=16, pady=(16,4))
    inp1 = text_area(tab, height=5)
    inp1.pack(fill="x", padx=16)

    label(tab, "Texte 2 :", bold=True).pack(anchor="w", padx=16, pady=(12,4))
    inp2 = text_area(tab, height=5)
    inp2.pack(fill="x", padx=16)

    score_var = tk.StringVar(value="—")
    score_label = tk.Label(tab, textvariable=score_var, bg=PANEL,
                           fg="#f38ba8", font=("Segoe UI", 22, "bold"))

    def run():
        t1 = inp1.get("1.0", tk.END).strip()
        t2 = inp2.get("1.0", tk.END).strip()
        if not t1 or not t2:
            messagebox.showwarning("Attention", "Entrez les deux textes.")
            return
        try:
            score = similarity(t1, t2)
            score_var.set(f"Score : {score}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    styled_btn(tab, "Comparer", run).pack(pady=12)
    label(tab, "Similarité cosinus :", bold=True).pack(anchor="w", padx=16)
    score_label.pack(pady=8)

# --------------------------
# Main
# --------------------------
def main():
    root = tk.Tk()
    root.title("NLP Assistant")
    root.geometry("700x600")
    root.configure(bg=BG)
    root.resizable(True, True)

    tk.Label(root, text="NLP Assistant", bg=BG, fg=ACCENT,
             font=("Segoe UI", 16, "bold")).pack(pady=(16, 4))
    tk.Label(root, text="Analyse et transformation de textes",
             bg=BG, fg="#6c7086", font=("Segoe UI", 9)).pack(pady=(0, 12))

    style = ttk.Style()
    style.theme_use("default")
    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=PANEL, foreground=TEXT_COLOR,
                    font=("Segoe UI", 10), padding=[14, 6])
    style.map("TNotebook.Tab", background=[("selected", ACCENT)],
              foreground=[("selected", "white")])

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    tabs = {
        "Résumé": build_summarize_tab,
        "Mots-clés": build_keywords_tab,
        "Reformulation": build_reformulate_tab,
        "Similarité": build_similarity_tab,
    }

    for name, builder in tabs.items():
        frame = tk.Frame(notebook, bg=PANEL)
        notebook.add(frame, text=f"  {name}  ")
        builder(frame)

    root.mainloop()

if __name__ == "__main__":
    main()
