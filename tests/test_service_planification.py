from datetime import datetime
from tp2_2227667.domain.exceptions import DonneesInvalidesError
from tp2_2227667.application.service_planification import ServicePlanification
from tp2_2227667.domain.camion import Camion
from tp2_2227667.domain.chauffeur import Chauffeur
from decimal import Decimal
import pytest

def test_chauffeur_et_camion_disponibles():
    service = ServicePlanification()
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

    depart = datetime(2026, 12, 1, 9, 0)
    arrivee = datetime(2026, 12, 1, 12, 0)

    resultat = service.verifier_disponibilite(
        chauffeur,
        camion,
        depart,
        arrivee,
    )

    assert resultat is True

def test_chauffeur_indisponible():
    service = ServicePlanification()
    chauffeur = Chauffeur(
        identifiant=1,
        nom="Jean",
        prenom="Paul",
        numero_permis="P12345",
        disponible=False,
    )
    camion = Camion(
        identifiant=1,
        immatriculation="ABC123",
        capacite_kg=Decimal("1000"),
    )

    depart = datetime(2026, 12, 1, 9, 0)
    arrivee = datetime(2026, 12, 1, 12, 0)

    resultat = service.verifier_disponibilite(
        chauffeur,
        camion,
        depart,
        arrivee,
    )

    assert resultat is False
def test_arrivee_avant_depart_donne_une_erreur():
    service = ServicePlanification()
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

    depart = datetime(2026, 12, 1, 12, 0)
    arrivee = datetime(2026, 12, 1, 9, 0)

    with pytest.raises(DonneesInvalidesError):
        service.verifier_disponibilite(
            chauffeur,
            camion,
            depart,
            arrivee,
        )
