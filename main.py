from datetime import datetime, timedelta
from decimal import Decimal

from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from tp2_2227667.application.service_planification import ServicePlanification
from tp2_2227667.domain.camion import Camion
from tp2_2227667.domain.chauffeur import Chauffeur
from tp2_2227667.domain.commande_transport import CommandeTransport
from tp2_2227667.domain.exceptions import DonneesInvalidesError


class FenetrePrincipale(QMainWindow):
    """Fenêtre principale de l'application TranspoGest."""

    def __init__(self) -> None:
        super().__init__()

        self.service_planification = ServicePlanification()

        self.setWindowTitle("TranspoGest")
        self.resize(600, 400)

        titre = QLabel("Bienvenue dans TranspoGest")

        bouton_missions = QPushButton("Voir les missions")
        bouton_missions.clicked.connect(self.afficher_missions)

        bouton_ajouter = QPushButton("Ajouter une mission test")
        bouton_ajouter.clicked.connect(self.ajouter_mission_test)

        disposition = QVBoxLayout()
        disposition.addWidget(titre)
        disposition.addWidget(bouton_missions)
        disposition.addWidget(bouton_ajouter)

        contenu = QWidget()
        contenu.setLayout(disposition)
        self.setCentralWidget(contenu)

    def afficher_missions(self) -> None:
        """Affiche les détails des missions planifiées."""
        if not self.service_planification.missions:
            message = "Aucune mission planifiée pour le moment."
        else:
            details_missions = []

            for mission in self.service_planification.missions:
                details = (
                    f"Mission {mission.identifiant}\n"
                    f"Commande : {mission.commande_id}\n"
                    f"Chauffeur : {mission.chauffeur_id}\n"
                    f"Camion : {mission.camion_id}\n"
                    f"Départ : "
                    f"{mission.depart_prevu.strftime('%Y-%m-%d %H:%M')}\n"
                    f"Arrivée : "
                    f"{mission.arrivee_prevue.strftime('%Y-%m-%d %H:%M')}\n"
                    f"Statut : {mission.statut.value}"
                )
                details_missions.append(details)

            message = "\n\n".join(details_missions)

        QMessageBox.information(self, "Liste des missions", message)

    def ajouter_mission_test(self) -> None:
        """Ajoute une mission de démonstration avec le service."""
        identifiant = len(self.service_planification.missions) + 1
        depart = datetime.now()

        chauffeur = Chauffeur(
            identifiant=1,
            nom="Jean",
            prenom="Paul",
            numero_permis="P12345",
        )

        camion = Camion(
            identifiant=1,
            immatriculation="ABC123",
            capacite_kg=Decimal("1000"),
        )

        commande = CommandeTransport(
            identifiant=identifiant,
            client="Client test",
            adresse_depart="Montréal",
            adresse_arrivee="Québec",
            date_livraison_souhaitee=depart.date(),
            montant_total=Decimal("0"),
        )

        try:
            self.service_planification.planifier_mission(
                identifiant=identifiant,
                commande=commande,
                chauffeur=chauffeur,
                camion=camion,
                depart_prevu=depart,
                arrivee_prevue=depart + timedelta(hours=3),
            )
        except DonneesInvalidesError as erreur:
            QMessageBox.warning(
                self,
                "Mission non ajoutée",
                str(erreur),
            )
            return

        QMessageBox.information(
            self,
            "Mission ajoutée",
            f"La mission {identifiant} a été planifiée.",
        )


def main() -> None:
    application = QApplication([])
    fenetre = FenetrePrincipale()
    fenetre.show()
    application.exec()


if __name__ == "__main__":
    main()