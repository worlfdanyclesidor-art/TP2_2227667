from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class FenetrePrincipale(QMainWindow):
    """Fenêtre principale de l'application TranspoGest."""

    def __init__(self) -> None:
        super().__init__()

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
        """Affiche un message quand le bouton est cliqué."""
        print("La liste des missions sera affichée ici.")


def main() -> None:
    application = QApplication([])
    fenetre = FenetrePrincipale()
    fenetre.show()
    application.exec()


if __name__ == "__main__":
    main()