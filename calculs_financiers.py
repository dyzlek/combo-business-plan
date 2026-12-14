# Prévisionnel financier de COMBO (bar à jeux vidéo + street food).
# Toutes les hypothèses sont ici : changez-les puis relancez `python calculs_financiers.py`.
# Montants en euros HT.

JOURS_OUVERTS = 300                      # 50 semaines x 6 jours (fermé le lundi)
VISITES_PAR_JOUR = [50, 60, 66]          # fréquentation moyenne : année 1, 2, 3
PANIER_HT = {"jeu": 6.0, "food": 9.0, "boissons": 4.0}   # par visite (~21,5 € TTC)
PRIVATISATIONS_PAR_MOIS = [3, 5, 6]
PRIX_PRIVATISATION_HT = 600
TOURNOIS_PAR_AN = [24, 32, 40]
RECETTE_TOURNOI_HT = 300                 # inscriptions + sponsor local

# Coûts variables (part du CA de chaque activité)
COUT_FOOD = 0.30
COUT_BOISSONS = 0.25
COUT_PRIVAT = 0.30
COUT_TOURNOI = 0.40                      # lots
FRAIS_CB = 0.01

# Charges fixes hors personnel (par an)
CHARGES_FIXES = {
    "Loyer + charges (180 m²)": [32400, 32400, 33000],
    "Énergie, eau, internet": [10800, 11000, 11300],
    "Assurances": [1800, 1800, 1900],
    "Expert-comptable": [2400, 2400, 2500],
    "Frais bancaires": [480, 480, 480],
    "Logiciels (caisse, réservation, licences jeux)": [2400, 2400, 2500],
    "Communication / marketing": [12000, 10000, 10000],
    "Abonnement diffusion sport (CHR) + Sacem": [4600, 4600, 4700],
    "Entretien, réparations": [3600, 3600, 3800],
    "Fournitures, divers": [1800, 1800, 1900],
    "Frais d'établissement": [2000, 0, 0],
    "CFE": [0, 600, 700],
}

# Charge ponctuelle de l'année 1, payée avec le financement de départ (déjà comptée dans les besoins) :
# elle pèse sur le résultat de l'année 1 mais pas sur la trésorerie mensuelle, ni sur le seuil (charges récurrentes).
LANCEMENT = "Soirée et campagne d'ouverture"
PONCTUEL = [4000, 0, 0]

# Personnel : (salaire net mensuel par année, coefficient coût employeur / net)
PERSONNEL = {
    "Associé gérant (président)": ([1500, 1800, 2000], 1.8),
    "Associé gérant (directeur général)": ([1500, 1800, 2000], 1.8),
    "Cuisinier (CDI)": ([1600, 1650, 1700], 1.45),
    "Animateur de salle / barman (CDI)": ([1500, 1550, 1600], 1.45),
    "Animateur mi-temps (dès l'année 2)": ([0, 800, 850], 1.45),
    "Alternant communication": ([700, 700, 700], 1.0),
}

# Investissements : (montant, durée d'amortissement en années ; 0 = non amorti)
INVESTISSEMENTS = {
    "Travaux et aménagement": (42000, 10),
    "Équipement cuisine": (18000, 5),
    "12 postes PC gaming + 6 espaces consoles + 2 casques VR + écran géant": (27400, 3),
    "Mobilier (fauteuils, tables, comptoir)": (10000, 5),
    "Logiciels, site web, licences": (3600, 3),
    "Dépôt de garantie (3 mois de loyer)": (7200, 0),
    "Stock de départ": (3000, 0),
    "Soirée et campagne d'ouverture": (4000, 0),
}
TRESORERIE_DEPART = 34800               # ~2 mois de charges fixes
APPORTS = 20000                          # 2 associés x 10 000 €
PRET_HONNEUR = 30000                     # prêts personnels aux associés (0 %, 5 ans), apportés en compte courant ; la société rembourse le compte courant 500 €/mois
PRET_BANCAIRE = 100000                   # 7 ans
TAUX_BANQUE = 0.045


def ca_annee(a):
    v = VISITES_PAR_JOUR[a] * JOURS_OUVERTS
    d = {k: v * p for k, p in PANIER_HT.items()}
    d["privatisations"] = PRIVATISATIONS_PAR_MOIS[a] * 12 * PRIX_PRIVATISATION_HT
    d["tournois"] = TOURNOIS_PAR_AN[a] * RECETTE_TOURNOI_HT
    return v, d


def variables(d):
    tot = sum(d.values())
    return (d["food"] * COUT_FOOD + d["boissons"] * COUT_BOISSONS
            + d["privatisations"] * COUT_PRIVAT + d["tournois"] * COUT_TOURNOI
            + tot * FRAIS_CB)


def mensualite(capital, taux_an, mois):
    r = taux_an / 12
    return capital * r / (1 - (1 + r) ** -mois)


def tableau_emprunt():
    m = mensualite(PRET_BANCAIRE, TAUX_BANQUE, 84)
    restant, interets, capital = PRET_BANCAIRE, [0, 0, 0], [0, 0, 0]
    for i in range(36):
        it = restant * TAUX_BANQUE / 12
        interets[i // 12] += it
        capital[i // 12] += m - it
        restant -= m - it
    return m, interets, capital


def impot(res):
    if res <= 0:
        return 0
    return min(res, 42500) * 0.15 + max(0, res - 42500) * 0.25


def main():
    total_invest = sum(v for v, _ in INVESTISSEMENTS.values())
    besoins = total_invest + TRESORERIE_DEPART
    ressources = APPORTS + PRET_HONNEUR + PRET_BANCAIRE
    print(f"BESOINS {besoins:,.0f}  RESSOURCES {ressources:,.0f}")
    amort = sum(v / d for v, d in INVESTISSEMENTS.values() if d)
    m, interets, capital = tableau_emprunt()
    print(f"Mensualité banque {m:,.2f} €/mois ; prêt d'honneur {PRET_HONNEUR/60:,.0f} €/mois")
    print(f"Dotations aux amortissements {amort:,.0f} €/an")
    deficit_report = 0
    for a in range(3):
        v, d = ca_annee(a)
        ca = sum(d.values())
        var = variables(d)
        fixes = sum(x[a] for x in CHARGES_FIXES.values())
        perso = sum(n[a] * 12 * c for n, c in PERSONNEL.values())
        ebe = ca - var - fixes - perso - PONCTUEL[a]
        rex = ebe - amort
        rcai = rex - interets[a]
        base = rcai + deficit_report
        if base < 0:
            deficit_report, imp = base, 0
        else:
            deficit_report, imp = 0, impot(base)
        rn = rcai - imp
        caf = rn + amort
        remb = capital[a] + PRET_HONNEUR / 5
        taux_marge = (ca - var) / ca
        seuil = (fixes + perso + amort + interets[a]) / taux_marge
        print(f"\nANNEE {a+1}: visites {v:,} | CA {ca:,.0f} " + str({k: round(x) for k, x in d.items()}))
        print(f"  achats/var {var:,.0f}  marge {taux_marge:.1%}  fixes {fixes:,.0f}  personnel {perso:,.0f}")
        print(f"  EBE {ebe:,.0f} ({ebe/ca:.1%})  amort {amort:,.0f}  REX {rex:,.0f}  interets {interets[a]:,.0f}")
        print(f"  RCAI {rcai:,.0f}  IS {imp:,.0f}  RESULTAT NET {rn:,.0f}")
        print(f"  CAF {caf:,.0f}  remboursements {remb:,.0f}  ecart {caf-remb:,.0f}")
        marge_visite = sum(PANIER_HT.values()) - PANIER_HT["food"]*COUT_FOOD - PANIER_HT["boissons"]*COUT_BOISSONS - sum(PANIER_HT.values())*FRAIS_CB
        marge_events = d["privatisations"]*(1-COUT_PRIVAT-FRAIS_CB) + d["tournois"]*(1-COUT_TOURNOI-FRAIS_CB)
        seuil_visites = (fixes + perso + amort + interets[a] - marge_events) / (marge_visite * JOURS_OUVERTS)
        print(f"  SEUIL {seuil:,.0f} € HT de CA ; soit {seuil_visites:.1f} clients/jour (prevu {VISITES_PAR_JOUR[a]}) ; marge/visite {marge_visite:.2f}")
    tresorerie_mensuelle()


RAMPE_AN1 = [30, 36, 42, 46, 50, 52, 44, 46, 56, 60, 64, 74]   # clients/jour, moyenne = 50


def tresorerie_mensuelle():
    """Trésorerie de l'année 1 mois par mois (simplifiée, hors TVA)."""
    m, _, _ = tableau_emprunt()
    fixes = (sum(x[0] for x in CHARGES_FIXES.values()) + sum(n[0] * 12 * c for n, c in PERSONNEL.values())) / 12
    panier = sum(PANIER_HT.values())
    marge_visite = panier - PANIER_HT["food"]*COUT_FOOD - PANIER_HT["boissons"]*COUT_BOISSONS - panier*FRAIS_CB
    events = (PRIVATISATIONS_PAR_MOIS[0]*12*PRIX_PRIVATISATION_HT*(1-COUT_PRIVAT-FRAIS_CB) + TOURNOIS_PAR_AN[0]*RECETTE_TOURNOI_HT*(1-COUT_TOURNOI-FRAIS_CB)) / 12
    tre = TRESORERIE_DEPART
    out = []
    for i, c in enumerate(RAMPE_AN1):
        flux = c * 25 * marge_visite + events - fixes - m - PRET_HONNEUR / 60
        tre += flux
        out.append(round(tre))
        print(f"  mois {i+1:2d}: {c} clients/j  flux {flux:8,.0f}  tresorerie {tre:9,.0f}")
    print("TRESO", out)


def scenario_prudent(baisse=0.20, mois_reduction=6):
    """Année 1 avec 20 % de clients en moins (40/jour au lieu de 50).
    Mesure : les deux associés divisent leur salaire par deux pendant les 6 premiers mois."""
    m, interets, _ = tableau_emprunt()
    panier = sum(PANIER_HT.values())
    marge_visite = panier - PANIER_HT["food"]*COUT_FOOD - PANIER_HT["boissons"]*COUT_BOISSONS - panier*FRAIS_CB
    perte = baisse * JOURS_OUVERTS * VISITES_PAR_JOUR[0] * marge_visite          # marge perdue sur l'année
    v, d = ca_annee(0)
    ca = sum(d.values()); fixes = sum(x[0] for x in CHARGES_FIXES.values())
    perso = sum(n[0] * 12 * c for n, c in PERSONNEL.values())
    amort = sum(v_ / d_ for v_, d_ in INVESTISSEMENTS.values() if d_)
    rcai = ca - variables(d) - fixes - perso - PONCTUEL[0] - amort - interets[0] - perte
    economie_mois = sum(n[0] * c for k, (n, c) in PERSONNEL.items() if "Associé" in k) / 2
    print(f"\nSCENARIO PRUDENT : marge perdue {perte:,.0f}  resultat sans mesure {rcai:,.0f}"
          f"  avec mesure {rcai + economie_mois*mois_reduction:,.0f} (economie {economie_mois:,.0f} €/mois)")
    fixes_m = (fixes + perso) / 12
    events = (PRIVATISATIONS_PAR_MOIS[0]*12*PRIX_PRIVATISATION_HT*(1-COUT_PRIVAT-FRAIS_CB) + TOURNOIS_PAR_AN[0]*RECETTE_TOURNOI_HT*(1-COUT_TOURNOI-FRAIS_CB)) / 12
    for mesure in (False, True):
        tre, out = TRESORERIE_DEPART, []
        for i, c in enumerate(RAMPE_AN1):
            tre += c * (1 - baisse) * 25 * marge_visite + events - fixes_m - m - PRET_HONNEUR / 60 + (economie_mois if mesure and i < mois_reduction else 0)
            out.append(round(tre))
        print(f"  tresorerie {'avec' if mesure else 'sans'} mesure : {out}  (minimum {min(out):,})")


def bilan():
    """Bilan simplifié en fin d'année 1, 2, 3 (aucun dividende, IS payé l'année suivante, BFR nul)."""
    amortissables = sum(v for v, d in INVESTISSEMENTS.values() if d)
    autres = sum(v for k, (v, d) in INVESTISSEMENTS.items() if not d and k != LANCEMENT)   # dépôt, stock
    amort = sum(v / d for v, d in INVESTISSEMENTS.values() if d)
    m, interets, capital = tableau_emprunt()
    tre, cumul, reste_banque, is_du = TRESORERIE_DEPART, 0, PRET_BANCAIRE, 0
    for a in range(3):
        v, d = ca_annee(a)
        ca = sum(d.values())
        ebe = ca - variables(d) - sum(x[a] for x in CHARGES_FIXES.values()) - sum(n[a] * 12 * c for n, c in PERSONNEL.values()) - PONCTUEL[a]
        rcai = ebe - amort - interets[a]
        imp = impot(rcai)
        tre += ebe + PONCTUEL[a] - interets[a] - capital[a] - PRET_HONNEUR / 5 - is_du
        is_du = imp; cumul += rcai - imp; reste_banque -= capital[a]
        honneur = PRET_HONNEUR - PRET_HONNEUR / 5 * (a + 1)
        actif = [amortissables - amort * (a + 1), autres, tre]
        passif = [APPORTS, cumul, reste_banque, honneur, is_du]
        print(f"\nBILAN fin annee {a+1}: ACTIF immo nettes {actif[0]:,.0f} | depot+stock {actif[1]:,.0f} | tresorerie {actif[2]:,.0f} = {sum(actif):,.0f}")
        print(f"   PASSIF capital {passif[0]:,.0f} | resultats cumules {passif[1]:,.0f} | banque {passif[2]:,.0f} | comptes courants (prets d honneur) {passif[3]:,.0f} | IS a payer {passif[4]:,.0f} = {sum(passif):,.0f}")


if __name__ == "__main__":
    main()
    scenario_prudent()
    bilan()
