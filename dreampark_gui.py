import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from typing import Dict, List

from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Acces import Acces
from Implementation.Voiture import Voiture
from Implementation.Client import Client
from Implementation.Abonnement import Abonnement
from Implementation.Service import Service
from Implementation.Livraison import Livraison
from Implementation.Entretien import Entretien
from Implementation.Maintenance import Maintenance
from Implementation.Placement import Placement
from Implementation.Statistiques import Statistiques


class DreamParkApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("DreamPark - Interface graphique")
        self.geometry("900x600")

        # --- Données du modèle ---

        self.parking = Parking("DreamPark")
        # quelques places pour tester
        self.parking.ajouter_place(Place(1, 0, 5.0, 2.0))
        self.parking.ajouter_place(Place(2, 0, 5.0, 2.0))
        self.parking.ajouter_place(Place(3, -1, 6.0, 2.5))

        self.acces_principal = Acces("Principal", self.parking)

        self.clients: Dict[int, Client] = {}
        self.voitures: Dict[str, Voiture] = {}
        self.abonnements: List[Abonnement] = []

        self.placements_en_cours: Dict[str, Placement] = {}
        self.tous_les_placements: List[Placement] = []
        self.stats = Statistiques(self.tous_les_placements)

        # --- Interface graphique ---

        self._build_ui()
        self._refresh_parking_view()
        self._refresh_stats_view()

    # ------------------------------------------------------------------
    # Construction de l'UI
    # ------------------------------------------------------------------
    def _build_ui(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill=tk.BOTH, expand=True)

        # Onglets
        self.frame_clients = ttk.Frame(notebook)
        self.frame_parking = ttk.Frame(notebook)
        self.frame_stats = ttk.Frame(notebook)

        notebook.add(self.frame_clients, text="Clients & voitures")
        notebook.add(self.frame_parking, text="Parking")
        notebook.add(self.frame_stats, text="Statistiques")

        self._build_tab_clients()
        self._build_tab_parking()
        self._build_tab_stats()

    # --- Onglet Clients & voitures ---
    def _build_tab_clients(self):
        f = self.frame_clients

        # Formulaire client
        frm_client = ttk.LabelFrame(f, text="Nouveau client")
        frm_client.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        ttk.Label(frm_client, text="Id :").grid(row=0, column=0, sticky="e")
        ttk.Label(frm_client, text="Nom :").grid(row=1, column=0, sticky="e")
        ttk.Label(frm_client, text="Prénom :").grid(row=2, column=0, sticky="e")
        ttk.Label(frm_client, text="Téléphone :").grid(row=3, column=0, sticky="e")
        ttk.Label(frm_client, text="Email :").grid(row=4, column=0, sticky="e")

        self.entry_id_client = ttk.Entry(frm_client, width=10)
        self.entry_nom = ttk.Entry(frm_client, width=20)
        self.entry_prenom = ttk.Entry(frm_client, width=20)
        self.entry_tel = ttk.Entry(frm_client, width=20)
        self.entry_email = ttk.Entry(frm_client, width=20)

        self.entry_id_client.grid(row=0, column=1, padx=5, pady=2)
        self.entry_nom.grid(row=1, column=1, padx=5, pady=2)
        self.entry_prenom.grid(row=2, column=1, padx=5, pady=2)
        self.entry_tel.grid(row=3, column=1, padx=5, pady=2)
        self.entry_email.grid(row=4, column=1, padx=5, pady=2)

        # Formulaire voiture
        frm_voiture = ttk.LabelFrame(f, text="Voiture")
        frm_voiture.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        ttk.Label(frm_voiture, text="Immatriculation :").grid(row=0, column=0, sticky="e")
        ttk.Label(frm_voiture, text="Longueur (m) :").grid(row=1, column=0, sticky="e")
        ttk.Label(frm_voiture, text="Hauteur (m) :").grid(row=2, column=0, sticky="e")

        self.entry_immat = ttk.Entry(frm_voiture, width=15)
        self.entry_longueur = ttk.Entry(frm_voiture, width=10)
        self.entry_hauteur = ttk.Entry(frm_voiture, width=10)

        self.entry_immat.grid(row=0, column=1, padx=5, pady=2)
        self.entry_longueur.grid(row=1, column=1, padx=5, pady=2)
        self.entry_hauteur.grid(row=2, column=1, padx=5, pady=2)

        btn_enregistrer = ttk.Button(
            f, text="Enregistrer client + voiture",
            command=self._ui_enregistrer_client_voiture
        )
        btn_enregistrer.pack(pady=10)

        # Liste des clients
        frm_liste = ttk.LabelFrame(f, text="Clients enregistrés")
        frm_liste.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.txt_clients = tk.Text(frm_liste, height=10)
        self.txt_clients.pack(fill=tk.BOTH, expand=True)

    # --- Onglet Parking ---
    def _build_tab_parking(self):
        f = self.frame_parking

        frm_top = ttk.Frame(f)
        frm_top.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        ttk.Label(frm_top, text="Immatriculation :").grid(row=0, column=0, sticky="e")
        self.entry_immat_parking = ttk.Entry(frm_top, width=15)
        self.entry_immat_parking.grid(row=0, column=1, padx=5)

        btn_entrer = ttk.Button(
            frm_top, text="Faire entrer",
            command=self._ui_faire_entrer_voiture
        )
        btn_entrer.grid(row=0, column=2, padx=5)

        btn_sortir = ttk.Button(
            frm_top, text="Reprendre",
            command=self._ui_reprendre_voiture
        )
        btn_sortir.grid(row=0, column=3, padx=5)

        # Affichage des places
        frm_places = ttk.LabelFrame(f, text="État des places")
        frm_places.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.txt_places = tk.Text(frm_places)
        self.txt_places.pack(fill=tk.BOTH, expand=True)

        # Log
        frm_log = ttk.LabelFrame(f, text="Journal")
        frm_log.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.txt_log = tk.Text(frm_log)
        self.txt_log.pack(fill=tk.BOTH, expand=True)

    # --- Onglet Statistiques ---
    def _build_tab_stats(self):
        f = self.frame_stats

        frm = ttk.LabelFrame(f, text="Statistiques globales")
        frm.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.txt_stats = tk.Text(frm)
        self.txt_stats.pack(fill=tk.BOTH, expand=True)

        btn_refresh = ttk.Button(
            f, text="Rafraîchir les statistiques",
            command=self._refresh_stats_view
        )
        btn_refresh.pack(pady=10)

    # ------------------------------------------------------------------
    # Actions côté modèle, appelées par l'UI
    # ------------------------------------------------------------------
    def _ui_enregistrer_client_voiture(self):
        try:
            identifiant = int(self.entry_id_client.get())
        except ValueError:
            messagebox.showerror("Erreur", "Id client invalide.")
            return

        if identifiant in self.clients:
            messagebox.showerror("Erreur", "Un client avec cet id existe déjà.")
            return

        nom = self.entry_nom.get().strip()
        prenom = self.entry_prenom.get().strip()
        tel = self.entry_tel.get().strip() or None
        email = self.entry_email.get().strip() or None

        if not nom or not prenom:
            messagebox.showerror("Erreur", "Nom et prénom sont obligatoires.")
            return

        client = Client(identifiant, nom, prenom, tel, email)
        self.clients[identifiant] = client

        # Voiture
        immat = self.entry_immat.get().strip().upper()
        if not immat:
            messagebox.showerror("Erreur", "Immatriculation obligatoire.")
            return

        if immat in self.voitures:
            voiture = self.voitures[immat]
        else:
            try:
                longueur = float(self.entry_longueur.get())
                hauteur = float(self.entry_hauteur.get())
            except ValueError:
                messagebox.showerror("Erreur", "Longueur/hauteur invalides.")
                return

            voiture = Voiture(immat, longueur, hauteur)
            self.voitures[immat] = voiture

        messagebox.showinfo(
            "Succès",
            f"Client {prenom} {nom} et voiture {immat} enregistrés."
        )

        self._log(f"[Client] {prenom} {nom} (id {identifiant}) avec {immat}")
        self._refresh_client_view()

    def _ui_faire_entrer_voiture(self):
        immat = self.entry_immat_parking.get().strip().upper()
        if not immat:
            messagebox.showerror("Erreur", "Veuillez saisir une immatriculation.")
            return

        voiture = self.voitures.get(immat)
        if voiture is None:
            messagebox.showerror(
                "Erreur", "Voiture inconnue. Enregistrez d'abord le client/voiture."
            )
            return

        place = self.acces_principal.entrer_voiture(voiture)
        if place is None:
            messagebox.showwarning(
                "Parking plein",
                "Aucune place disponible pour cette voiture."
            )
            self._log(f"[Entrée refusée] {immat} - parking plein.")
            self._refresh_parking_view()
            return

        entree = datetime.now()
        placement = Placement(voiture, place, entree, self.acces_principal.get_nom())
        self.placements_en_cours[immat] = placement
        self.tous_les_placements.append(placement)

        self._log(
            f"[Entrée] {immat} garée place {place.get_numero()} "
            f"(niveau {place.get_niveau()})."
        )
        self._refresh_parking_view()
        self._refresh_stats_view()

    def _ui_reprendre_voiture(self):
        immat = self.entry_immat_parking.get().strip().upper()
        if not immat:
            messagebox.showerror("Erreur", "Veuillez saisir une immatriculation.")
            return

        placement = self.placements_en_cours.get(immat)
        if placement is None:
            messagebox.showwarning(
                "Info",
                "Aucun placement en cours pour cette voiture."
            )
            return

        voiture_sortie = self.acces_principal.reprendre_voiture(immat)
        if voiture_sortie is None:
            messagebox.showerror(
                "Erreur",
                "La voiture n'a pas été trouvée dans le parking."
            )
            return

        sortie = datetime.now()
        placement.cloturer(sortie, self.acces_principal.get_nom())
        del self.placements_en_cours[immat]

        self._log(f"[Sortie] {immat} a quitté le parking.")
        self._refresh_parking_view()
        self._refresh_stats_view()

    # ------------------------------------------------------------------
    # Rafraîchissement des vues
    # ------------------------------------------------------------------
    def _refresh_client_view(self):
        self.txt_clients.delete("1.0", tk.END)
        if not self.clients:
            self.txt_clients.insert(tk.END, "Aucun client enregistré.\n")
            return

        for c in self.clients.values():
            self.txt_clients.insert(
                tk.END,
                f"- Id {c.get_id()} : {c.get_prenom()} {c.get_nom()}"
                f" (tel={c.get_telephone()}, email={c.get_email()})\n"
            )

    def _refresh_parking_view(self):
        self.txt_places.delete("1.0", tk.END)

        self.txt_places.insert(
            tk.END,
            f"Parking : {self.parking.get_nom()}\n"
            f"Nombre de places : {self.parking.get_nb_places()}\n"
            f"Places libres    : {self.parking.get_nb_places_libres()}\n\n"
        )

        for place in self.parking.get_places():
            if place.est_libre():
                etat = "LIBRE"
            else:
                etat = f"OCUPPÉE par {place.get_voiture().get_immatriculation()}"
            self.txt_places.insert(
                tk.END,
                f"Place {place.get_numero()} (niveau {place.get_niveau()}): {etat}\n"
            )

    def _refresh_stats_view(self):
        self.txt_stats.delete("1.0", tk.END)
        # stats tient une référence sur la liste tous_les_placements
        self.txt_stats.insert(
            tk.END,
            f"Nombre total de placements : {self.stats.nb_passages_total()}\n"
        )

        self.txt_stats.insert(tk.END, "\nPassages par voiture :\n")
        par_voiture = self.stats.nb_passages_par_voiture()
        if not par_voiture:
            self.txt_stats.insert(tk.END, "  Aucun placement.\n")
        else:
            for immat, nb in par_voiture.items():
                self.txt_stats.insert(tk.END, f"  - {immat} : {nb}\n")

        self.txt_stats.insert(
            tk.END,
            f"\nTemps moyen de stationnement (min) : "
            f"{self.stats.temps_moyen_stationnement():.2f}\n"
        )
        self.txt_stats.insert(
            tk.END,
            f"Chiffre d'affaires des services (€) : "
            f"{self.stats.chiffre_affaires_services():.2f}\n"
        )

    def _log(self, message: str):
        self.txt_log.insert(tk.END, message + "\n")
        self.txt_log.see(tk.END)


if __name__ == "__main__":
    app = DreamParkApp()
    app.mainloop()
