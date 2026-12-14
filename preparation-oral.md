# COMBO : fiche de préparation de l'oral

Bar à jeux vidéo, street food maison et grands matchs. Oral de 20 minutes, suivi de 5 minutes de questions.

## 1. À faire avant l'oral

- [ ] Ouvrir `diaporama.html` dans un éditeur de texte, aller tout en bas, dans `CONFIG`, et vérifier vos noms et la ville (Béziers) : tout est déjà rempli.
- [ ] **Envoyer le PowerPoint par Gmail à l'enseignante** (la consigne l'exige) : `COMBO_business_plan.pptx` (3,5 Mo), avec les notes de chaque diapo. Les diapos y sont des images fidèles au HTML (la 3D y est figée). `COMBO_business_plan.pdf` est la même chose en PDF, à joindre aussi par sécurité.
- [ ] **Imprimer `antiseche.pdf`** (3 pages) : le déroulé minute par minute avec les mots-clés de chaque diapo, puis les chiffres par cœur et les réponses courtes au jury.
- [ ] Si possible, faire un **petit questionnaire** (Google Forms, 30 personnes de la classe ou de l'entourage) avec des questions du type « Viendriez-vous ? », « Combien de fois par mois ? », « Combien dépenseriez-vous ? ». Placez ensuite **un** chiffre à l'oral, sur la diapo 14.
- [ ] Vérifier sur leurs sites les cases « ~ » de la diapo 16 pour **EVA Béziers** et **Xtreme Bowling**. Ce sont des estimations.
- [ ] **Animations 3D** (couverture et maquette du bar, diapo 6) : three.js est intégré dans `diaporama.html`, donc elles marchent **sans internet**. Sans internet, seules les polices changent un peu. Si l'ordinateur n'a pas de carte graphique compatible, le plan 2D s'affiche à la place. En dernier recours, présentez avec le .pptx ou le PDF.
- [ ] **Répéter deux fois avec la vue présentateur** (touche **P**, dans Chrome ou Edge). Elle affiche en grand qui parle (rouge : Nicolas, vert : Dylan) et les **mots-clés** de la diapo. Elle prévient en rouge quand c'est au tour de l'autre (« Relais »). Elle indique si vous êtes **en avance ou en retard** par rapport au repère de la diapo. Le texte complet reste caché sous « Texte complet » : à lire seulement en cas de trou.
- [ ] **Le jour J :** cliquez sur « Chrono à 0 » au moment où vous commencez. Parlez à partir des mots-clés, pas du texte. Regardez le jury, pas l'écran.

## 2. Qui parle quand (environ 20 minutes)

| Orateur | Diapos | Sujet | Durée |
|---|---|---|---|
| Nicolas Rapuzzi-Pisarczyk (président : finances, administration, cuisine et achats) | 1 à 4, 14 à 18, 21 à 23, 25, 26 | Introduction, équipe, projet, étude de marché, facteurs clés de succès, compte de résultat, trésorerie, demande | ~9 min 30 |
| Dylan Belledent (DG : salle de jeu, événements, communication) | 3 (sa partie), 5 à 13, 19, 20, 24 | Besoin, lieu, offre, business model, communication, objectifs marketing, investissements, CA, risques | ~10 min |

Les rôles sont modifiables : si vous préférez une autre répartition, échangez simplement les diapos entre vous. Chacun présente une partie des chiffres pour montrer que vous les maîtrisez tous les deux.

Touches pendant l'oral : flèches ou clic pour avancer, **N** pour afficher les notes à l'écran (à éviter devant le jury), **P** pour la vue présentateur dans une autre fenêtre, **F** pour le plein écran.

## 3. Les chiffres à connaître par cœur

| | Année 1 | Année 2 | Année 3 |
|---|---|---|---|
| Clients par jour (moyenne) | 50 | 60 | 66 |
| Chiffre d'affaires HT | 313 800 € | 387 600 € | 431 400 € |
| Excédent brut d'exploitation | 44 400 € (14 %) | 75 600 € (20 %) | 96 300 € (22 %) |
| Résultat net | **+17 000 €** | +43 100 € | +59 000 € |
| CAF (argent dégagé par l'activité) | 37 100 € | 63 300 € | 79 200 € |
| Remboursements d'emprunts | 18 400 € | 19 000 € | 19 600 € |

- **Investissement total : 150 000 €.** Il se compose de 42 000 € de travaux, 27 400 € de matériel de jeu, 18 000 € de cuisine, 10 000 € de mobilier, 17 800 € pour le reste (dépôt de garantie, stock, logiciels, ouverture) et 34 800 € de trésorerie de départ.
- **Financement :**
  - 20 000 € d'apports (10 000 € par associé) ;
  - 30 000 € de prêts d'honneur à 0 % sur 5 ans, soit 500 € par mois ;
  - **100 000 € de prêt bancaire sur 7 ans à 4,5 %, soit environ 1 390 € par mois.**
- **Dépense moyenne d'un client : 19 € HT**, soit environ 21,50 € TTC. Elle se décompose en 6 € de jeu, 9 € de nourriture et 4 € de boisson.
- **Seuil de rentabilité : 288 000 € de CA en année 1, soit environ 46 clients par jour.** Formule : charges fixes ÷ taux de marge. Le taux de marge est d'environ 78 %, c'est ce qui reste après les achats.
- **Trésorerie** : elle ne descend jamais sous 24 400 € (mois 3) et finit l'année 1 à 56 500 €.
- **Bilan** (diapo 23) : total de 151 600 € en fin d'année 1. En 3 ans, les capitaux propres passent de 20 000 € à 139 000 € et les dettes financières de 130 000 € à 73 000 €. Aucun dividende. Simplification : les frais de lancement (4 000 €) restent à l'actif avec le dépôt de garantie et le stock.
- **Scénario prudent** (40 clients par jour) : environ −25 000 € de résultat en année 1 sans réaction. Si les associés divisent leur salaire par deux pendant 6 mois (2 700 € d'économie par mois), le résultat remonte à −9 000 € et la trésorerie reste positive toute l'année (au plus bas 18 800 €). Calcul : `scenario_prudent()` dans `calculs_financiers.py`.

Tous les calculs se trouvent dans `calculs_financiers.py`. Si vous changez une hypothèse, relancez `python calculs_financiers.py`.

## 4. Hypothèses : d'où viennent les chiffres

- **Agencement du local** (diapo 6, maquette 3D) : 18 × 10 m, vitrine et entrée côté rue.
  - 12 postes PC en deux rangées dos à dos, et 6 salons consoles séparés par des cloisons (canapé + écran).
  - Salle de 32 places (8 tables de 4) face à l'écran géant, et des mange-debout en vitrine.
  - Bar de 8 tabourets avec la caisse.
  - Cuisine fermée (plancha, friteuse, hotte, frigo, plonge, passe vers le bar), réserve, 2 WC dont 1 accessible PMR.
  - Soit environ **70 places assises**.

- **Ouverture** : 300 jours par an, soit 50 semaines de 6 jours (fermé le lundi). Horaires : 14 h à 23 h, jusqu'à 1 h le vendredi et le samedi.
- **Fréquentation** : 50 clients par jour en moyenne en année 1, soit environ 30 au démarrage et 70 en fin d'année. Pour environ 70 places et 10 heures d'ouverture, c'est moins d'une place sur dix occupée en moyenne : c'est raisonnable.
- **Événements** :
  - privatisations : 3, puis 5, puis 6 par mois, à 600 € HT chacune ;
  - tournois : 24, puis 32, puis 40 par an, à 300 € de recettes chacun.
- **Coût des achats** : 30 % de la nourriture, 25 % des boissons, 40 % des tournois (les lots) et 1 % de frais de carte bancaire.
- **Personnel** (coût employeur ≈ 1,45 fois le net pour un salarié, ≈ 1,8 fois pour un dirigeant de SAS) :
  - 2 associés à plein temps : 1 500 € net, puis 1 800 €, puis 2 000 € ;
  - 1 cuisinier : 1 600 € net ;
  - 1 animateur-barman : 1 500 € net ;
  - 1 alternant ;
  - 1 animateur à mi-temps à partir de l'année 2.
- **Charges fixes** : loyer de 2 700 € par mois (charges comprises) pour 180 m², énergie 900 € par mois, communication 12 000 € la première année, abonnement professionnel pour diffuser les matchs et Sacem 4 600 € par an, comptable 200 € par mois, assurance 150 € par mois.
- **Amortissements** (le coût du matériel réparti sur sa durée de vie) : 20 100 € par an. Les travaux sont amortis sur 10 ans, la cuisine et le mobilier sur 5 ans, les PC, consoles et logiciels sur 3 ans.
- **Impôt sur les sociétés** : 15 % jusqu'à 42 500 € de bénéfice, 25 % au-delà.
- **Simplifications à assumer si on vous les signale** :
  - la TVA n'apparaît pas dans la trésorerie ;
  - les prix restent identiques sur les 3 ans ;
  - les taux de charges sociales sont arrondis. Pour des chiffres exacts, il faudrait passer par le simulateur de l'URSSAF.

## 5. Questions probables du jury, et réponses

**« Pourquoi Béziers ? »**
C'est une ville d'environ 81 500 habitants, avec une clientèle étudiante et une forte culture du rugby et du football. Nous n'y avons pas trouvé de bar à jeux vidéo : les offres les plus proches sont la réalité virtuelle (EVA) et le bowling avec laser game (Xtreme Bowling, à Villeneuve-lès-Béziers). Les loyers commerciaux y sont aussi plus bas qu'à Montpellier, où il existe déjà des bars gaming.


**« Pourquoi vous plutôt qu'un bar classique ou une salle LAN ? »**
Ils font une seule chose. Nous sommes les seuls à réunir le jeu, une vraie cuisine maison et les matchs. Cela fait venir des groupes mélangés : celui qui ne joue pas vient pour le burger ou le match.

**« 50 clients par jour, c'est réaliste ? »**
C'est une moyenne sur l'année : environ 30 au début et 70 en fin d'année, pour environ 70 places ouvertes 10 heures par jour. Notre seuil est de 46. Et même à 40 clients par jour, nous avons un plan (voir la diapo 24).

**« Comment avez-vous fixé vos prix ? »**
Nous nous sommes alignés sur le marché. Une heure en salle de jeu coûte généralement entre 4 et 6 €, et un burger « fait maison » entre 10 et 14 €. Nous restons accessibles pour les étudiants grâce au mardi à −20 %.

**« Que se passe-t-il si vous faites deux fois moins de clients ? »**
L'entreprise ne serait pas viable en l'état, et nous ne le cachons pas. Nous réduirions les horaires d'ouverture, les associés baisseraient leur salaire et nous miserions davantage sur les privatisations, qui sont réservées à l'avance. Le seuil de rentabilité est l'indicateur que nous suivrons chaque semaine.

**« Pourquoi êtes-vous rentables dès la première année ? C'est rare pour un bar. »**
Nos marges sont élevées : environ 78 % après les achats, parce qu'une heure de jeu ne coûte presque rien de plus. Nous avons aussi plusieurs sources de revenus et des salaires d'associés modestes la première année. Le bénéfice de l'année 1 reste mince (17 000 €) : nous sommes juste au-dessus du seuil.

**« Avez-vous le droit de faire jouer des clients à des jeux du commerce ? »**
Pas avec des licences grand public : il faut des **licences d'exploitation commerciale**, auprès des éditeurs ou de plateformes spécialisées pour les salles de jeu. C'est prévu dans nos charges de logiciels. De la même façon, pour diffuser les matchs, il faut un **abonnement professionnel** pour les bars, et nous l'avons budgété.

**« Et l'alcool ? »**
Nous prenons une licence restaurant : l'alcool n'est servi qu'avec un repas. Il faut aussi le **permis d'exploitation**, obtenu par une formation obligatoire. C'est un choix : nous voulons un lieu ouvert aux mineurs le mercredi et aux familles.

**« Quelles normes d'hygiène et de sécurité ? »**
Au moins une personne formée à l'hygiène alimentaire (formation obligatoire dans la restauration commerciale), les normes des établissements recevant du public (sécurité incendie, accessibilité) et une isolation phonique.

**« Vous n'avez pas d'expérience en restauration. »**
C'est vrai, et c'est pour cela que nous embauchons un cuisinier expérimenté. Nous gardons aussi une carte courte : moins de produits, moins de pertes, une qualité plus régulière.

**« Pourquoi une SAS et pas une SARL ? »**
Nous sommes 2 associés et les statuts d'une SAS sont plus souples. Nous ne risquons que nos apports. Les dirigeants sont assimilés salariés, donc mieux protégés. Et il sera plus facile d'accueillir un investisseur pour un deuxième COMBO.

**« Qu'est-ce qu'un prêt d'honneur ? »**
Un prêt personnel à 0 %, sans garantie, accordé aux créateurs par des réseaux comme Initiative France. Il est souvent égal à 1 ou 1,5 fois l'apport personnel, et la banque le compte comme de l'apport.

**« Que se passe-t-il quand le matériel sera dépassé ? »**
Les PC et les consoles sont amortis sur 3 ans. L'argent que dégage l'activité (79 000 € en année 3) permet de les renouveler sans emprunter de nouveau.

**« Deux mois de trésorerie, ce n'est pas un peu juste ? On conseille souvent trois mois. »**
Nos 34 800 € couvrent deux mois de **toutes** les charges, salaires compris. Au point le plus bas, il reste encore 24 400 €. Et si la banque le demande, nous pouvons négocier un différé de remboursement sur les premiers mois.

**« Dans votre soirée type, le groupe dépense 30 € par personne. Pourquoi 21,50 € en moyenne ? »**
La soirée type montre un client qui reste toute la soirée. Beaucoup viennent seulement jouer une heure, ou seulement manger : la moyenne de 21,50 € TTC tient compte de tout le monde.

**« Pourquoi les banques vous suivraient-elles ? »**
Nos remboursements sont couverts 2 fois par la CAF dès l'année 1, la trésorerie ne devient jamais négative, et les associés apportent 50 000 € (en comptant les prêts d'honneur) pour 100 000 € empruntés.

## 6. Mini-lexique (pour ne pas être piégé)

- **CA HT** : le chiffre d'affaires sans la TVA.
- **EBE** (excédent brut d'exploitation) : ce que l'activité rapporte avant amortissements, intérêts et impôt.
- **Résultat net** : le bénéfice final, une fois tout payé.
- **CAF** (capacité d'autofinancement) : environ le résultat net + les amortissements, c'est-à-dire l'argent réellement dégagé pour rembourser et réinvestir.
- **Amortissement** : on répartit le coût d'un achat durable (PC, travaux) sur sa durée de vie.
- **Seuil de rentabilité** : le CA minimum pour ne pas perdre d'argent. Formule : charges fixes ÷ taux de marge.
- **BFR** (besoin en fonds de roulement) : l'argent bloqué dans l'activité. Il est presque nul dans la restauration, car les clients paient tout de suite.

## 7. Sources citées

- SELL, bilan du marché du jeu vidéo 2025 (5,86 Md€, +2,9 %) : https://www.sell.fr/sites/default/files/espace-presse/cp_sell_-_bilan_marche_2025.pdf
- SELL / Médiamétrie, « L'Essentiel du jeu vidéo » (40,2 millions de joueurs) : https://www.sell.fr/sites/default/files/essentiel-jeu-video/ejv_avril_2026_final_.pdf
- Baromètre France Esports 2023 (11,8 millions de pratiquants ou spectateurs) : https://www.france-esports.org/wp-content/uploads/2023/10/Barometre-France-Esports-2023-Rapport.pdf
- Gira Conseil, étude restauration 2024 (1,7 milliard de burgers) : https://www.tendancehotellerie.fr/articles-breves/communique-de-presse/24411-article/en-avant-premiere-la-sortie-de-l-etude-restauration-2024-de-gira-le-secteur-de-la-restauration-est-polymorphe-et-fragmente
- Gira, indice burger 2025 (−6,9 % en deux ans) : https://consonews.ma/news/food-boissons/restauration-rapide-la-consommation-de-burgers-recule-la-pizza-resiste
- Béziers, population 2024 (81 456 habitants, INSEE, repris par l'iFRAP) : https://www.ifrap.org/sites/default/files/documents/2026-03/B%C3%A9ziers.pdf
- EVA Béziers (réalité virtuelle) : https://www.eva.gg/en-FR/locations/beziers-34
- Xtreme Bowling, Villeneuve-lès-Béziers : https://www.visit-occitanie.com/en/fiche/equipement/xtreme-bowling-villeneuve-les-beziers_TFOLOILAR034FS000RK
- Règles de financement et de prévisionnel : cours 2023 « Guide Business plan V2 » et « Guide pratique sur les plans prévisionnels » (Autrement Conseil), dossier `ancien cours 2023/`.
