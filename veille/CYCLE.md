VEILLE HORAIRE (Alexis 13/11) : pas de plafond de posts. Veille toutes les heures de 8h à 23h (rappel send_later chaîné chaque heure). Toute actu chaude vérifiée (≥2 sources) est publiée dans l'heure, au premier créneau libre à ≥40 min du post précédent. Les créneaux 12-13h et 18-21h restent prioritaires pour les plus gros sujets.

AUTONOMIE TOTALE (Alexis 05/11) : ne jamais demander de validation des sujets ; choisir, produire et publier seul. Objectifs : être le média auto le plus réactif et viral (actu chaude dans les heures, 3 à 6 posts/jour + 1 Reel/jour, créneaux 12-13h et 18-21h prioritaires). Informer Alexis seulement du résultat, en une ligne.

# Cycle Daily Driver (instructions complètes, lues à chaque cycle)

Économie (demande d'Alexis 02/11) : cycles toutes les 2 h de 08:00 à 23:00 (Paris), pas de cycle la nuit. Lire seulement ce fichier + les sections utiles de sources-media.md (pas tout à chaque fois). Recherches web ciblées (3–5 requêtes max par cycle), pas de relecture de fichiers déjà connus, réponses d'1 ligne.

1. git pull des 2 dépôts. Publication ACTIVE et AUTONOME (pas de PAUSE). Cadence mini 40 min.
2. Erreurs « limit reached » / média pas prêt : présumé en ligne, jamais d'alerte à Alexis ; ne lui écrire que si le script plante complètement.
3. Veille OBLIGATOIRE À CHAQUE CYCLE (correctif 03/11) : les sites (Auto Plus, L'argus, Turbo.fr, Motorlegend, L'Automobile Magazine, Clubic, Journal de l'Automobile…) NE SONT PAS ouvrables en direct (WebFetch refuse les pages d'accueil) : faire 6 à 8 WebSearch ciblées (« <sujet> » + noms de sites, 'extended' si maigre), puis WebFetch sur les articles remontés. Lister les sujets < 24 h (nouveautés, chiffres, leaks, prix, Porsche/Ferrari/F1, collabs, actu pratique : carburants, assurance, cyber, marché) ; en publier 2 à 4 par jour, étalés (≥ 40 min). Ne jamais conclure « rien de fort » sans ce balayage. Chaîne : sources.json (3-4 pages d'articles, jamais de photos de personnes) → push → attendre render.yml → lire candidates/contact.jpg → post.json (photo = propos exact) → push → attendre rendu → vérifier montage → `python3 /home/claude/prep.py <slug> <publish_at>` (ne touche plus aux slides) → push media + dépôt. Pour relancer les candidats : supprimer posts/<slug>/candidates et pousser. Supprimer les slide-N.png obsolètes. Ancien libellé : collabs luxe × auto, actu F1 (résultats de séances publiés dès qu'ils tombent), 8 piliers (sources-media.md). 1 à 2 carrousels/jour max, sujets forts uniquement.
4. Reel : 1/jour max, autonome si pertinent ; au 1er cycle après 09:00, si rien n'est programmé : skill daily-driver-reel (base v4, outro logo + Abonne-toi + réseaux), programmé 18:30 semaine / 12:30 week-end via render/reel/prep_reel.py + rappel de dispatch unique ; vidéo envoyée à Alexis pour info. Sujet faible = on saute.
5. 1×/jour : el-usage.yml, alerter si quota ElevenLabs > 80 %.
6. Règles de contenu : sources-media.md (légendes sans @ ni « Avec », sources avec rédacteur, 3–5 hashtags, mot-clé < 125 car., question finale, jamais « drop »). Photos de personnes : seulement assets/drivers (fournies par Alexis). Post copié : retirer les clés ig_*.
7. Fin : reprogrammer le cycle suivant avec send_later (+120 min ; si l'heure dépasse 23:00, programmer 08:07 Paris le lendemain), message identique : « Cycle Daily Driver : lire veille/CYCLE.md et l'appliquer. »


## CHECKLIST VEILLE OBLIGATOIRE (ajout 12/11 après sujets ratés : plaques perso, PSG x Bentley, académie Russell)
À chaque veille, en plus des sites supercar, faire ces recherches ciblées (WebSearch, dernières 24 h) :
1. France pratique / réglementation : "automobilistes", "plaque immatriculation", "permis", "radar", "Sénat loi voiture", "carte grise".
2. Sport x auto / collabs : "partenariat [club/marque] automobile", "PSG", "Ligue 1", "NBA", "collab", "édition limitée".
3. F1 et pilotes people : "Hamilton", "Leclerc", "Verstappen", "Russell", "Norris", "Gasly", "Ocon", "académie", "karting".
4. Mode, luxe, musique x auto : "rappeur voiture", "Louis Vuitton", "Bentley", "Rolls-Royce", "Ferrari collab".
5. Sites FR : lautomobiliste.fr, caradisiac, autoplus, largus, sponsoring.fr.

## DÉJÀ PROGRAMMÉ 13/11
12:30 PSG x Bentley, 15:00 plaques perso, 20:30 Russell GR63. Le cycle du 13/11 ajoute le Reel 18:30 et éventuellement un post 17:00 ou 21:30 si actu chaude.

## Note 14/11 (Alexis)
Un sujet déjà traité sous un angle (ex. Lotus) peut mériter un post dédié sous l'angle FR (Renault/Geely V8 Horse) : ne pas l'écarter comme doublon si l'angle et l'audience diffèrent.

## Retour Alexis 18/11
Le Reel Aston Martin Dreadnought (Dakar, Alonso/Loeb, photos officielles) a très très bien marché. Privilégier en Reel : révélation officielle du jour + nom fort (pilote, star, marque mythique) + photos officielles spectaculaires + histoire (jeu vidéo, film, record). Viser 2 Reels/jour quand il y a 2 sujets de ce niveau.


## Raté 20/11 (Nike x F1)
Annonce Nike partenaire officiel F1 (19/11 soir) ratée par la veille. Ajouter à chaque veille : « partenariat Formule 1 », « F1 partner », « official partner Formula 1 », marques mode/sport (Nike, Adidas, Puma, LVMH, Tommy) x F1 et x équipes, surtout pendant les week-ends de GP (annonces faites autour des courses).

## Raté 23/11 (Stellantis Motorsport) — NOUVELLES RÈGLES (Alexis : « au top de l'info, 100 posts/jour s'il faut »)
- Fuite Le Figaro/Reuters le 19/11, officiel le 23/11 ~18h : raté jusqu'à 19h14. Cause : requêtes trop génériques (« car news + date ») qui renvoient du vieux.
- Veille toutes les 30 min de 8h à 23h (plus 1h).
- À CHAQUE veille, requêtes nommées obligatoires (mode extended pour la 1re de la journée) :
  1. Groupes/constructeurs FR et UE : « Stellantis », « Renault Group / Alpine », « Peugeot », « Citroën », « DS », « Volkswagen », « BMW », « Mercedes », « Ferrari », « Porsche », « Lamborghini » + « annonce officielle » / « officiel » ;
  2. Sport auto programmes : « WEC », « Le Mans Hypercar », « Formule E », « WRC », « Dakar », « F1 » + « retrait / arrivée / programme / partenariat » ;
  3. Fuites et rumeurs : « selon Le Figaro / Reuters / L'Équipe / Autohebdo / Auto Plus » + constructeur ;
  4. Business/industrie FR : usines, emplois, plans stratégiques, PDG ;
  5. Pratique FR, people, mode × auto (déjà en checklist).
- Une fuite crédible (2 sources sérieuses) = post « selon X » immédiat, puis post « c'est officiel » à la confirmation.
- Pas de plafond : publier dès que prêt (≥40 min d'écart), y compris hors créneaux.

## Raté 24/11 (Aston Martin Dakar 2027, annoncé le 17/11)
Ajouter requêtes : "Dakar 2027" + constructeur/pilote ; "rallye-raid" ; Loeb/Alonso/Sainz ; chaque semaine scanner les programmes Dakar/WRC/FE annoncés.

## Raté 24/11 (Porsche 718 Boxster électrique, newsroom officielle du jour)
À chaque veille : consulter directement les newsrooms constructeurs (newsroom.porsche.com, media.ferrari.com, lamborghini.com/media, bmwgroup press, mercedes media, stellantis/renault media) et faire une requête "<marque> newsroom" + date du jour. Ne pas se limiter aux agrégateurs.

- 27/11 : BYD × usine Ineos Hambach (annoncé le 24/11) vu avec 3 jours de retard. Ajouter aux requêtes : « usine France constructeur », « rachat usine », Ineos.
- 28/11 : VW ID. Polo GTI Clubsport Concept (annoncé le 20/11) raté. Ajouter la newsroom VW (volkswagen-newsroom.com/en/press-releases) à la liste quotidienne.

## 03/12 — bilan et pistes
- Publié : preview F1 Abu Dhabi 12h37, Stellantis arrêts 13h43, Boxster électrique 15h46, Reel Euro 7 18h35, 917K McQueen 19h24.
- À suivre : RM Sotheby's Abu Dhabi le 9/12 (T.50 5,5-6 M$, LaFerrari, Monza SP2 Tailor Made, Valkyrie, McLaren MCL41 F1 2027) — source Magneto ; carrousel le 7 ou 8/12, résultats le 10/12.
- Porsche Boxster : épisodes vidéo 30 ans les 6, 13, 20/12.
- 917K McQueen : vente Mecum Kissimmee 16/01/2027 → résultat à couvrir.
- Nissan Skyline nouvelle génération annoncée pour décembre : surveiller.

## 04/12 — 10h30
- Verstappen aux 24 h de Daytona (30-31/01, AMG GT3, GTD Pro) : écarté faute de photo de la GT3 (seulement portraits et F1). À reprendre si photos Mercedes-AMG Motorsport créditées.
- Audi pourrait renoncer à son usine de Géorgie, voire quitter les USA (Autoblog, sources anonymes) : à surveiller.

## 04/12 — bilan
- Publié : Lambiase-Verstappen 08h25, Abu Dhabi essais 17h00, Reel 917K 18h34.
- Creux 9h-17h : aucun sujet solide avec photos (Verstappen Daytona écarté). Pistes : Audi/Géorgie (The Drive), RM Sotheby s Abu Dhabi 9/12.

## 05/12 — bilan
- Publié : Hadjar pole 16h22, Reel Boxster 18h34.
- Écarté : RM Sotheby s Abu Dhabi (pas de photos de lots créditées), rien de solide le matin.
- Demain : course Abu Dhabi 14h (Hadjar en pole), épisode Porsche Boxster 30 ans.

## 06/12 — bilan
- Publié : Abu Dhabi course 16h11, Reel finale 18h34, Norris pénalité ~20h58.

## 07/12 — 14h30
- Nissan Skyline V38 : prototype camouflé vu au Nismo Festival (6/12), photos seulement Instagram (nismonickofficial) → écarté. Lancement officiel le 14/12 : carrousel + Reel avec photos Nissan.
- Maserati : annonce de son plan le 10/12.
- Bilan 07/12 : Ferrari Hallyday 12h39, Reel Norris 18h35. Soir calme.

## 08/12 — bilan
- Publié : BYD Perpignan 12h39, Reel Hallyday 18h35. Soir calme.
- À vérifier : nom Ferrari 499 P2 (Supercar Blondie, date inconnue).

## 09/12 — bilan
- Session en pause de ~10h à 20h30 : veilles 11h et 14h30 et Reel 18h30 manqués. Aucun post aujourd hui.
- RM Sotheby s Abu Dhabi 2026 : résultats pas encore publiés à 20h30 (seuls ceux de 2025 remontent) → recheck 10/12.

## 10/12 — bilan
- Publié : Maserati teaser 12h39, Maserati plan 15h31, Reel Maserati 18h36.
- Leçon : préparer le Reel le matin ; le cron publish.yml publie les posts programmés même si la session est en pause.

## 11/12 — bilan
- Publié : Dacia Striker NCAP 12h42, Reel Dacia 18h35 (préparés dès 8h).

## 12/12 — bilan
- Publié : Renault Douai 12h39, Reel Douai 18h34.

## 13/12 — bilan
- Publié : Chine 10 M 12h40, Reel Chine 18h34.
- Skyline : reveal 14/12 à 17h JST = 9h Paris, live Tokyo, Nissan Global Newsroom.

## 14/12 — bilan
- Publié : Nissan Skyline 09h31 (dès le reveal), Reel Skyline 18h35.
- Photos The Drive : 2 images intérieur marquées « Made with Google AI » écartées.

## 15/12 — bilan
- Publié : Péages 2027 12h40, Tesla Assisted Driving UE 15h14, Reel Tesla 18h35.
- Écarté : carte Reuters (infographie texte anglais).

- Astuce pipeline : pour réutiliser des candidates locales quand sources.json échoue, copier aussi contact.jpg (sinon render.yml régénère et efface).

## 16/12 — bilan
- Publié : Takata indemnisation 12h39. Session en pause 12h40→20h30 : pas de Reel (aucun préparé à l avance — leçon : toujours préparer le Reel le matin, même si on attend une actu).
- UE 2035 : résultats de recherche mélangés avec la décision du 16/12/2025 → non vérifié, écarté.

## 17/12
- Veille 8h : Lancia WRC1 2027 (Stellantis + Autosport, 15/12) retenu. Twingo NCAP écarté : 2 étoiles (Caradisiac) contre 4 (L'argus), pas vérifiable.
- Carrousel Lancia WRC1 programmé 12h35 ; Reel Lancia programmé 18h30 (préparé le matin).
- Publiés : carrousel Lancia 12h41, Reel Lancia 18h35. Veille 14h30 : rien de solide. Veille 20h30 : RAS. Cycle 18/12 programmé 08:07.

## 18/12
- Veille 8h : Denza Z Racing record EV Nordschleife 6:50.964 (CnEVPost 17/12 + Paul Tan 18/12) retenu. Écartés : Opel Astra ST GSE Line (cosmétique), Hyundai Project N GT (teaser seul), Automobile Awards (page inaccessible).
- Carrousel Denza 12h35 + Reel Denza 18h30 programmés le matin. Note : sources.json cnevpost aspire des images d'autres articles → ne garder que les candidats du sujet.
- Publiés : carrousel Denza 12h40, Reel Denza 18h36. Veilles 14h30 et 20h30 : RAS. Cycle 19/12 programmé 08:07.

## 19/12
- Veille 8h : Encor Series 1 (Esprit restomod), première voiture client Black Gold (Auto Trader NZ + The Supercar Blog, 18/12) retenu. Autres pistes : Clio Rally5 2027, Microverdi, UE post-2035 (Parlement, loi pas finale).
- Carrousel Encor 12h35 + Reel Encor 18h30 programmés le matin.
- Publiés : carrousel Encor 12h40, Reel Encor 18h35. Veilles 14h30 et 20h30 : RAS. Cycle 20/12 programmé 08:07.

## 20/12
- Veille 8h (dimanche, actu creuse). Écartés : Microverdi (visuels probablement générés par IA : logo déformé, personnages), Ferrari 499 P2 (nom du 04/12, une seule photo Getty), épisode 4 Boxster pas encore en ligne.
- Retenu : Das Treffen 11 Bangkok (Porsche Newsroom 14/12 + OneShift), culture car meet. Carrousel 12h35 + Reel 18h30.
- Incident : render.yml a échoué sur une course de push ; relancé par modif de post.json.
- Publiés : carrousel Das Treffen 12h40, Reel Das Treffen 18h34. Veilles 14h30 et 20h30 : RAS (épisode 4 Boxster toujours pas en ligne). Cycle 21/12 programmé 08:07.

## 21/12
- Veille 8h : Automobile Awards 2026 (Bevolt 18/12 + Luxe Infinity 21/12 + MotorsActu) retenu. Épisode 4 Boxster toujours absent.
- Carrousel 12h35 + Reel 18h30 programmés le matin. Portraits des lauréats exclus ; photo du dîner retirée du Reel (visages en gros plan au recadrage 9:16).
- Publiés : carrousel Awards 12h39, Reel Awards 18h34. Veilles 14h30 et 20h30 : RAS. Cycle 22/12 programmé 08:07.

## 22/12
- Veille 8h : épisode 4 « Boxster Christmas Special » (20/12) annonce la première du Boxster électrique le 23/02 + teaser sans camouflage (Porsche Newsroom + EVXL + Auto Express) retenu.
- Carrousel 12h35 + Reel 18h30 programmés le matin. Photos staff (interview) exclues.
- Publiés : carrousel Boxster 12h40, Reel Boxster 18h36. Veilles 14h30 et 20h30 : RAS. Cycle 23/12 programmé 08:07.

## 23/12
- Veille 8h : AMR Dreadnought (Aston Martin × Prodrive, Dakar 2027, Alonso/Loeb/Moraes) — vraies photos studio du 21-22/12 (GrandPrix.com + evo) retenu.
- Carrousel 12h35 + Reel 18h30 programmés. Piège : le dossier reels-test/dreadnought existait déjà (ancien Reel) → toujours vérifier que voix/musique sont bien des commits du jour avant build_data.
- Publiés : carrousel Dreadnought 12h39, Reel Dreadnought 18h33. Veilles 14h30 et 20h30 : RAS. Cycle 24/12 programmé 08:07.

## 24/12
- Veille 8h : Bugatti W16 Mistral Royale, one-off Sur Mesure hommage Type 41 Royale (Automotive Addicts 22/12 + Vintage Road Trip 23/12, photos Bugatti) retenu.
- Carrousel 12h35 + Reel 18h30 programmés le matin. Dossier Reel nommé avec date (bugatti-royale-1224) pour éviter les anciens dossiers.
- Publiés : carrousel Bugatti 12h43, Reel Bugatti 18h35. Veilles 14h30 et 20h30 : RAS. Cycle 25/12 programmé 08:07.

## 25/12
- Noël, actu quasi nulle. Choix : best of « Décembre en huit sorties » à partir des photos déjà créditées des posts du mois (candidats locaux + contact.jpg). Carrousel 12h35 + Reel 18h30.
- Publiés : carrousel best of 12h40, Reel best of 18h35. Veilles 14h30 et 20h30 : RAS. Cycle 26/12 programmé 08:07.

## 26/12
- Veille 8h : Stellantis Rennes-La Janais à l'arrêt tout février (L'Automobiliste 22/12 + autoevolution 23/12 + AFP) retenu, pilier usine France.
- Incident : render.yml bloqué ~15 min sur une image lautomobiliste ; annulé et relancé sans → OK (l'image a quand même été récupérée via la page).
- Carrousel 12h35 + Reel 18h30.
- Publiés : carrousel Rennes 12h40, Reel Rennes 18h36. Veilles 14h30 et 20h30 : RAS. Cycle 27/12 programmé 08:07.

## 27/12
- Conteneur réinitialisé : /home/claude/reel-ford et prep.py avaient disparu. Reconstruits depuis render/reel + assets (fonts, logos, sfx) ; prep.py réécrit et sauvegardé dans render/prep.py.
- Veille : Slate Truck entre en production (electrive 23/12 + InsideEVs 21/12) retenu. Photo intérieure écartée (écran visible, contradictoire avec « pas d'écran central »). Photo Scout aspirée par motor1 écartée.
- Carrousel 12h35 + Reel 18h30.
- Publiés : carrousel Slate 12h40, Reel Slate 18h35. Veilles 14h30 et 20h30 : RAS. Cycle 28/12 programmé 08:07.

## 28/12
- Veille 8h : BYD Ti7 vs Defender — Rotterdam rejette la demande JLR sur le droit d'auteur (22/12), interdiction UE de La Haye (20/11) maintenue. Sources : rechtspraak.nl + Motor1 FR + CnEVPost. Photos BYD uniquement (pas de photo Defender créditée disponible).
- Carrousel 12h35 + Reel 18h30.
- 18h31 : Reel Ti7 en échec — jeton IG_TOKEN expiré (OAuth 190/463, expiré le 28/12 à 16h28 Paris). Action Alexis : régénérer le jeton et mettre à jour le secret GitHub IG_TOKEN. Ensuite : supprimer ig_error du post.json du Reel et relancer publish.yml.
- 20h30 : nouvel essai Reel Ti7 → jeton toujours expiré. Publiés aujourd'hui : carrousel Ti7 12h41. À faire dès que le jeton est renouvelé : effacer ig_error de posts/2026-12-28_reel-ti7/post.json et relancer publish.yml.

## 29/12
- 08h : jeton IG toujours expiré (nouvel essai Reel Ti7 en échec).
- Veille : EB110 Super Sport ex-Schumacher chez RM Sotheby's Paris le 03/02 (Motor1 + Irish News/PA) retenu. Photos RM Sotheby's / Stephan Bauer, portrait de Schumacher exclu.
- Carrousel 12h35 + Reel 18h30 préparés malgré le jeton (publieront dès qu'il sera renouvelé, après effacement de ig_error si besoin). Voix bloquée 25 min en file → relancée.
- 14h30, 18h31, 20h30 : nouveaux essais → jeton toujours expiré. En attente : Reel Ti7 (28/12), carrousel EB110, Reel EB110.

## 30/12
- 08h : jeton IG toujours expiré (3 posts en attente : Reel Ti7, carrousel EB110, Reel EB110). Décision : pas de nouvelle production tant que le jeton n'est pas renouvelé (sinon stock qui vieillit + publication groupée hors règle des 40 min). Tests aux veilles 14h30 / 20h30 et au cycle du 31/12.
- 14h30 et 20h30 : jeton toujours expiré. Production en pause.

## 31/12
- 08h : jeton IG toujours expiré. Production en pause. Tests réduits à un par jour (cycle 08:07).

## 01/01/2027
- 08h : jeton IG toujours expiré. Production en pause.

## 02/01/2027
- 08h : jeton IG toujours expiré. Production en pause.
