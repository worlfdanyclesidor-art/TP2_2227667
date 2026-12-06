# Diagramme de classes — TranspoGest

```plantuml
@startuml
skinparam classAttributeIconSize 0
title TranspoGest — Gestion du transport de marchandises

class Client {
  identifiant: int
  nom: str
  courriel: str
  telephone: str
  adresse: str
}

class Chauffeur {
  identifiant: int
  nom: str
  prenom: str
  numero_permis: str
  disponible: bool
}

class Camion {
  identifiant: int
  immatriculation: str
  capacite_kg: Decimal
  disponible: bool
}

class Marchandise {
  identifiant: int
  nom: str
  poids_unitaire_kg: Decimal
  description: str
}

class LigneCommande {
  marchandise: Marchandise
  quantite: int
  calculer_poids(): Decimal
}

class CommandeTransport {
  identifiant: int
  client: str
  adresse_depart: str
  adresse_arrivee: str
  date_livraison_souhaitee: date
  montant_total: Decimal
  statut: StatutCommande
  lignes: list[LigneCommande]
  ajouter_marchandise(marchandise: Marchandise, quantite: int): None
  calculer_poids_total(): Decimal
}

class MissionTransport {
  identifiant: int
  commande_id: int
  chauffeur_id: int
  camion_id: int
  depart_prevu: datetime
  arrivee_prevue: datetime
  statut: StatutMission
  depart_reel: datetime | None
  arrivee_reelle: datetime | None
  demarrer(instant: datetime): None
  terminer(instant: datetime): None
  annuler(): None
}

class Paiement {
  identifiant: int
  commande_id: int
  date_paiement: datetime
  montant: Decimal
  mode_paiement: str
  reference: str
}

class Entretien {
  identifiant: int
  camion_id: int
  date_entretien: date
  type_entretien: str
  cout: Decimal
  kilometrage: int
  description: str
}

class ServicePlanification {
  missions: list[MissionTransport]
  verifier_disponibilite(chauffeur: Chauffeur, camion: Camion, depart_prevu: datetime, arrivee_prevue: datetime): bool
  planifier_mission(identifiant: int, commande: CommandeTransport, chauffeur: Chauffeur, camion: Camion, depart_prevu: datetime, arrivee_prevue: datetime): MissionTransport
  chercher_mission(identifiant: int): MissionTransport
}

class FenetrePrincipale {
  afficher_missions(): None
  ajouter_mission_test(): None
}

enum StatutCommande {
  EN_ATTENTE
  CONFIRMEE
  TERMINEE
  ANNULEE
}

enum StatutMission {
  PLANIFIEE
  EN_COURS
  LIVREE
  ANNULEE
}

CommandeTransport "1" *-- "0..*" LigneCommande : contient
LigneCommande "0..*" --> "1" Marchandise : concerne
CommandeTransport "1" --> "0..1" MissionTransport : planifiée en
MissionTransport "0..*" --> "1" Chauffeur : utilise
MissionTransport "0..*" --> "1" Camion : utilise
CommandeTransport "1" --> "0..*" Paiement : reçoit
Camion "1" --> "0..*" Entretien : possède
ServicePlanification ..> CommandeTransport : planifie
ServicePlanification ..> Chauffeur : vérifie
ServicePlanification ..> Camion : vérifie
FenetrePrincipale ..> ServicePlanification : utilise

@enduml
```