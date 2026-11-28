from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from tp2_2227667.domain.exceptions import DonneesInvalidesError


@dataclass
class Entretien:
    """Représente une intervention d'entretien effectuée sur un camion."""

    identifiant: int
    camion_id: int
    date_entretien: date
    type_entretien: str
    cout: Decimal
    kilometrage: int
    description: str

    def __post_init__(self) -> None:
        """Valide les principales données de l'entretien."""
        if self.identifiant <= 0 or self.camion_id <= 0:
            raise DonneesInvalidesError(
                "Les identifiants de l'entretien et du camion doivent être positifs."
            )
        if not self.type_entretien.strip():
            raise DonneesInvalidesError(
                "Le type d'entretien ne peut pas être vide."
            )
        if self.cout < 0:
            raise DonneesInvalidesError(
                "Le coût de l'entretien ne peut pas être négatif."
            )
        if self.kilometrage < 0:
            raise DonneesInvalidesError(
                "Le kilométrage ne peut pas être négatif."
            )
        if not self.description.strip():
            raise DonneesInvalidesError(
                "La description de l'entretien ne peut pas être vide."
            )