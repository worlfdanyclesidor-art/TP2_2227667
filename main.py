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

        disposition = QVBoxLayout()
        disposition.addWidget(titre)
        disposition.addWidget(bouton_missions)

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


def main() -> None:
    application = QApplication([])
    fenetre = FenetrePrincipale()
    fenetre.show()
    application.exec()


if __name__ == "__main__":
    main()