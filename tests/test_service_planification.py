from datetime import datetime
from decimal import Decimal

import pytest

from tp2_2227667.application.service_planification import ServicePlanification
from tp2_2227667.domain.camion import Camion
from tp2_2227667.domain.chauffeur import Chauffeur
from tp2_2227667.domain.exceptions import DonneesInvalidesError
from tp2_2227667.domain.mission_transport import MissionTransport


def test_chauffeur_et_camion_disponibles() -> None:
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

    depart = datetime(2026, 12, 7, 9, 0)
    arrivee = datetime(2026, 12, 7, 12, 0)

    resultat = service.verifier_disponibilite(
        chauffeur,
        camion,
        depart,
        arrivee,
    )

    assert resultat is True


def test_chauffeur_indisponible() -> None:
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

    depart = datetime(2026, 12, 7, 9, 0)
    arrivee = datetime(2026, 12, 7, 12, 0)

    resultat = service.verifier_disponibilite(
        chauffeur,
        camion,
        depart,
        arrivee,
    )

    assert resultat is False


def test_arrivee_avant_depart_donne_une_erreur() -> None:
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

    depart = datetime(2026, 12, 7, 12, 0)
    arrivee = datetime(2026, 12, 7, 9, 0)

    with pytest.raises(DonneesInvalidesError):
        service.verifier_disponibilite(
            chauffeur,
            camion,
            depart,
            arrivee,
        )


def test_meme_chauffeur_et_camion_ne_peuvent_pas_avoir_deux_missions_en_meme_temps() -> None:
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

    mission_existante = MissionTransport(
        identifiant=1,
        commande_id=1,
        chauffeur_id=1,
        camion_id=1,
        depart_prevu=datetime(2026, 12, 7, 9, 0),
        arrivee_prevue=datetime(2026, 12, 7, 12, 0),
    )

    service.missions.append(mission_existante)

    resultat = service.verifier_disponibilite(
        chauffeur,
        camion,
        datetime(2026, 12, 7, 10, 0),
        datetime(2026, 12, 7, 13, 0),
    )

    assert resultat is False