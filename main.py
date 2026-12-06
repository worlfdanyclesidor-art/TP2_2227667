from datetime import datetime, timedelta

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
from tp2_2227667.domain.mission_transport import MissionTransport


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
        """Affiche les missions planifiées."""
        if not self.service_planification.missions:
            message = "Aucune mission planifiée pour le moment."
        else:
            message = "\n".join(
                f"Mission {mission.identifiant} : {mission.statut.value}"
                for mission in self.service_planification.missions
            )

        QMessageBox.information(self, "Liste des missions", message)

    def ajouter_mission_test(self) -> None:
        """Ajoute une mission de démonstration à la liste."""
        identifiant = len(self.service_planification.missions) + 1
        depart = datetime.now()

        mission = MissionTransport(
            identifiant=identifiant,
            commande_id=identifiant,
            chauffeur_id=1,
            camion_id=1,
            depart_prevu=depart,
            arrivee_prevue=depart + timedelta(hours=3),
        )

        self.service_planification.missions.append(mission)

        QMessageBox.information(
            self,
            "Mission ajoutée",
            f"La mission {identifiant} a été ajoutée.",
        )


def main() -> None:
    application = QApplication([])
    fenetre = FenetrePrincipale()
    fenetre.show()
    application.exec()


if __name__ == "__main__":
    main()