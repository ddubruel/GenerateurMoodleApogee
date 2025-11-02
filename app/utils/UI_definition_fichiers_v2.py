import tkinter as tk
from tkinter import messagebox
from typing import  Tuple

def reCodeAmphi(nom: str) -> str:
    match nom:
        case 'Informatique'    : return 'SAMPINFO' 
        case 'Petit_Valrose'   : return 'SAMPVAL'
        case 'Sc_Physiques'    : return 'SPHYS2'
        case 'Biologie'        : return 'SAMPBIOL'
        case 'Mathématiques'   : return 'SAMPHIM'
        case 'Chimie'          : return 'SCHIMIE'
        case 'Géologie'        : return 'SAMPGEOL'
        case 'Sc_Naturelles'   : return 'SSNAT'
        case _:          raise ValueError(f"Code inconnu: {nom}. Revoir le fichier Apogée.")
        
        
def definitRemplissage(parent=None) -> tuple[list[Tuple[str, int, str]], list[tuple[str, str]], str]:

    """
    Répartition des étudiants par amphithéâtre + paramètres généraux (année, date, etc.).

    Sortie :
      - choix_amphi : [(nom_amphi, nb_étudiants, code_apogée), ...] pour les lignes cochées
      - params      : [(nom_variable, valeur), ...] pour :
            C_COD_ANU, DAT_DEB_PES, DUREE_EXA, HEURE_DEBUT, DUREE_EXA (doublon volontaire),
            LIB_EPR, COD_EPR
    """

    amphis_spec = [
        ("Petit_Valrose", 165),
        ("Chimie", 84),
        ("Mathématiques", 84),
        ("Sc_Physiques", 84),
        ("Informatique", 84),
        ("Sc_Naturelles", 84),
        ("Biologie", 25),
        ("Géologie", 25),
    ]
    
    codeApogee=[ reCodeAmphi(nom) for nom,maxi in amphis_spec]

    # --- fenêtre ---
    owns_root = False
    if parent is not None:
        win = tk.Toplevel(parent)
        win.transient(parent)
        win.grab_set()
    else:
        win = tk.Tk()
        owns_root = True

    win.title("Répartition – amphithéâtres")
    win.resizable(False, False)

    # --- frames ---
    f_top = tk.Frame(win, padx=12, pady=10)
    f_mid = tk.Frame(win, padx=12, pady=6)
    f_bot = tk.Frame(win, padx=12, pady=10)
    f_top.pack(fill="x")
    f_mid.pack(fill="x")
    f_bot.pack(fill="x")

    # --- entêtes ---
    tk.Label(f_mid, text="Amphi").grid(row=0, column=0, sticky="w", padx=(0, 8))
    tk.Label(f_mid, text="code apogée").grid(row=0, column=1, sticky="w", padx=(0, 8))
    tk.Label(f_mid, text="Valeur").grid(row=0, column=2, sticky="w", padx=(0, 8))
    tk.Label(f_mid, text="Max").grid(row=0, column=3, sticky="w", padx=(0, 8))

    # (nom, max_base, vAmphi, vInt, spin, lbl_max, entry_apogee, var_apogee, cb_amphi)
    selections = []
    total_var = tk.IntVar(value=0)

    def update_total(*_):
        """Somme des valeurs des lignes où Amphi est coché."""
        total = 0
        for nom, max_base, vA, vInt, _spin, _lbl_max, _entry, _vApogee, _cb in selections:
            if vA.get():
                try:
                    total += int(vInt.get() or 0)
                except ValueError:
                    pass
        total_var.set(total)
        lbl_total_val.config(text=f"Total (pour Apogee et liste principale Moodle) : {total}")
         

    # --- Gestion Amphi : active/désactive les champs de saisie ---
    def on_toggle_amphi(idx: int):
        nom, max_base, vA, vInt, spin, lbl_max, entry, vApogee, cb = selections[idx]
        state = ("normal" if vA.get() else "disabled")
        spin.configure(state=state)
        entry.configure(state=state)
        update_total()

    # --- Création des lignes ---
    for i, (nom, max_base) in enumerate(amphis_spec, start=1):
        row = i
        vA   = tk.IntVar(value=0)
        vInt = tk.StringVar(value=str(min(50, max_base)))  # défaut 50 borné au max
        vApogee = tk.StringVar(value= codeApogee[i-1] )  # code apogée par défaut

        # Spinbox (bornée au max de base)
        spin = tk.Spinbox(
            f_mid, from_=0, to=max_base, width=6, justify="right",
            textvariable=vInt, state="disabled", validate="key"
        )

        def _validate_int(P, max_b=max_base):
            if P == "":
                return True
            if P.isdigit():
                try:
                    return int(P) <= max_b
                except ValueError:
                    return False
            return False

        vcmd = (win.register(_validate_int), "%P")
        spin.configure(validatecommand=vcmd)
        spin.grid(row=row, column=2, sticky="w", padx=(0, 8))
        vInt.trace_add("write", lambda *_: update_total())

        # Label Max
        lbl_max = tk.Label(f_mid, text=str(max_base))
        lbl_max.grid(row=row, column=3, sticky="w", padx=(0, 8))

        # Checkbutton Amphi + nom
        cb_amphi = tk.Checkbutton(
            f_mid, text=nom, variable=vA,
            command=lambda idx=i-1: on_toggle_amphi(idx)
        )
        cb_amphi.grid(row=row, column=0, sticky="w", padx=(0, 8))

        # Entry 'code apogée'
        entry_apogee = tk.Entry(f_mid, textvariable=vApogee, width=16, state="disabled")
        entry_apogee.grid(row=row, column=1, sticky="w", padx=(0, 8))

        selections.append([nom, max_base, vA, vInt, spin, lbl_max, entry_apogee, vApogee, cb_amphi])

    # --- Bas de page : total ---
    lbl_total_val = tk.Label(
        f_bot,
        text=f"Total : 0",
        font=("Arial", 11, "bold")
    )
    lbl_total_val.pack(anchor="w")
    
    # --- Ligne nombre de tiers temps ---
    frm_tiers = tk.Frame(f_bot, pady=4)
    frm_tiers.pack(fill="x")

    tk.Label(frm_tiers, text="Nombre de tiers temps (dans un fichier moodle séparé)").pack(side="left")

    v_nb_tiers = tk.StringVar(value="2")   # valeur par défaut = 2
    entry_nb_tiers = tk.Entry(frm_tiers, textvariable=v_nb_tiers, width=5, justify="right")
    entry_nb_tiers.pack(side="right", padx=(0, 10))

    # --- Paramètres sous le total (étiquettes + entrées) ---
    # nom à afficher ; variable à renvoyer ; valeur par défaut
    param_defs = [
        ("annee",       "C_COD_ANU",   "ANNEE UNIVERSITAIRE 2025/2026"),
        ("date",        "DAT_DEB_PES", "05-NOV-25"),
        ("dure",        "DUREE_EXA",   "2h00"),
        ("heure_debut", "HEURE_DEBUT", "15h30"),
        ("duree",       "DUREE_EXA",   "2h00"),
        ("heure_fin", "HEURE_FIN", "17h30"),
        ("epreuve",     "LIB_EPR",     "Système 1"),
        ("code UE",     "COD_EPR",     "SPUS201"),
    ]

    params_vars: list[tuple[str, tk.StringVar, str]] = []  # (nom_variable, tkvar, nom_affiché)
    frm_params = tk.Frame(f_bot, pady=6)
    frm_params.pack(fill="x")

    for r, (aff, varname, default) in enumerate(param_defs):
        tk.Label(frm_params, text=f"{aff}").grid(row=r, column=0, sticky="w", padx=(0, 10), pady=2)
        v = tk.StringVar(value=default)
        e = tk.Entry(frm_params, textvariable=v, width=30)
        e.grid(row=r, column=1, sticky="w", pady=2)
        params_vars.append((varname, v, aff))

    frm_btn = tk.Frame(f_bot)
    frm_btn.pack(anchor="e", pady=(6, 0))

    choix_amphi: list[Tuple[str, int, str]] = []
    params_out: list[tuple[str, str]] = []
    nb_tiers_temps: str = "2"
    
    def do_validate():
        nonlocal choix_amphi, params_out, nb_tiers_temps
        out_amphi = []
        for nom, _max_base, vA, vInt, _spin, _lbl_max, _entry, vApogee, _cb in selections:
            if vA.get():
                try:
                    val = int(vInt.get() or 0)
                except ValueError:
                    val = 0
                out_amphi.append((nom, val, vApogee.get().strip()))
        choix_amphi = out_amphi

        out_params = []
        for varname, tkvar, _aff in params_vars:
            out_params.append((varname, tkvar.get()))
            
        params_out = out_params

        nb_tiers_temps = v_nb_tiers.get().strip()
        
        win.destroy()

    def do_cancel():
        win.destroy()

    tk.Button(frm_btn, text="Annuler", command=do_cancel).pack(side="right", padx=6)
    tk.Button(frm_btn, text="Valider", command=do_validate).pack(side="right")

    # --- Init ---
    update_total()

    win.protocol("WM_DELETE_WINDOW", do_cancel)
    win.wait_window()

    if owns_root:
        try:
            win.destroy()
        except Exception:
            pass

    return choix_amphi, params_out, int(nb_tiers_temps)


# Test autonome
if __name__ == "__main__":
    choix_amphi, params_out, nb_tiers_temps = definitRemplissage()
    print("Amphis :", choix_amphi,'\n')
    print("Params :", params_out,'\n')
    print("Nombre de tiers temps :", nb_tiers_temps,'\n')