from datetime import datetime

from tp2_2227667.domain.camion import Camion
from tp2_2227667.domain.chauffeur import Chauffeur
from tp2_2227667.domain.commande_transport import CommandeTransport
from tp2_2227667.domain.exceptions import DonneesInvalidesError
from tp2_2227667.domain.mission_transport import (
    MissionTransport,
    StatutMission,
)


class ServicePlanification:
    """Gère la planification des missions de transport."""

    def __init__(self) -> None:
        self.missions: list[MissionTransport] = []

    def verifier_disponibilite(
        self,
        chauffeur: Chauffeur,
        camion: Camion,
        depart_prevu: datetime,
        arrivee_prevue: datetime,
    ) -> bool:
        """Vérifie si le chauffeur et le camion sont disponibles."""

        if arrivee_prevue <= depart_prevu:
            raise DonneesInvalidesError(
                "L'arrivée doit être après le départ."
            )

        if not chauffeur.disponible:
            return False

        if not camion.disponible:
            return False

        for mission in self.missions:
            if mission.statut == StatutMission.ANNULEE:
                continue

            if mission.statut == StatutMission.LIVREE:
                continue

            meme_chauffeur = (
                mission.chauffeur_id == chauffeur.identifiant
            )
            meme_camion = mission.camion_id == camion.identifiant

            chevauchement = (
                depart_prevu < mission.arrivee_prevue
                and arrivee_prevue > mission.depart_prevu
            )

            if chevauchement and meme_chauffeur:
                return False

            if chevauchement and meme_camion:
                return False

        return True

    def planifier_mission(
        self,
        identifiant: int,
        commande: CommandeTransport,
        chauffeur: Chauffeur,
        camion: Camion,
        depart_prevu: datetime,
        arrivee_prevue: datetime,
    ) -> MissionTransport:
        """Crée une mission si le chauffeur et le camion sont disponibles."""

        disponible = self.verifier_disponibilite(
            chauffeur,
            camion,
            depart_prevu,
            arrivee_prevue,
        )

        if not disponible:
            raise DonneesInvalidesError(
                "Le chauffeur ou le camion n'est pas disponible."
            )

        mission = MissionTransport(
            identifiant=identifiant,
            commande_id=commande.identifiant,
            chauffeur_id=chauffeur.identifiant,
            camion_id=camion.identifiant,
            depart_prevu=depart_prevu,
            arrivee_prevue=arrivee_prevue,
        )

        self.missions.append(mission)

        return mission


    def chercher_mission(self, identifiant: int) -> MissionTransport:
        """Recherche une mission à partir de son identifiant."""

        for mission in self.missions:
            if mission.identifiant == identifiant:
                return mission

        raise DonneesInvalidesError(
            "Aucune mission ne correspond à cet identifiant."
        )

    def chercher_mission(self, identifiant: int) -> MissionTransport:
        """Recherche une mission par son identifiant."""

        for mission in self.missions:
            if mission.identifiant == identifiant:
                return mission

        raise DonneesInvalidesError(
            "Aucune mission ne correspond à cet identifiant."
        )