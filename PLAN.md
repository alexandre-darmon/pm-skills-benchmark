# pm-skills-benchmark : plan d'exécution

Source : `PRD.md` v1.0 (branche `docs/prd`, 2026-11-24). Ce plan découpe le PRD en lots livrables, dans l'ordre, avec ce qui peut être fait en autonomie et ce qui demande une action d'Alex.

Légende : 🤖 faisable par Claude dans le repo · 👤 action d'Alex requise · ⛔ bloquant pour la suite

---

## Lot 0 : décisions ouvertes à trancher (avant tout code) 👤⛔

| # | Décision (PRD §10) | Proposition | Qui |
| --- | --- | --- | --- |
| D1 | Modèle exécuteur | Modèle par défaut de l'abonnement, ID exact figé dans `config.yaml` | 👤 |
| D2 | Modèle juge (non-Claude, via OpenRouter) | Choisir le jour J selon dispo/prix ; tester 2 candidats pendant le pilote | 👤 + 🤖 (comparatif prix) |
| D3 | Sous-ensemble PM de `mohitagw15856/pm-claude-skills` | 🤖 propose une liste fichier par fichier, 👤 valide | 🤖 → 👤 |
| D4 | Briefs held-out | 2 sur 12 dans un repo privé ; lesquels (proposition : T04 et T08) | 👤 |
| D5 | Licence | MIT | 🤖 |
| D6 | Description du repo GitHub | Remplacer « per-skill evaluations and an overall rating » par « task-based, three axes, no overall rating » | 👤 (réglage GitHub) + 🤖 (README) |
| D7 | `evalblink` (cité §7) | **Tranché : `evalblink` ≥ 1.1 pour le jugement uniquement** (comparaison à l'aveugle avec ordre inversé, notation sur grille, calibration). L'exécution des agents et la détection du déclenchement restent dans ce repo : `evalblink` ne pilote pas Claude Code. Usage de l'outil de l'auteur annoncé dans le README | ✅ |

Points du PRD à vérifier tôt (pas des décisions, des faits) :
- `--max-budget-usd` est-il appliqué sous login abonnement ? (prévu au pilote)
- Isolation par arm via `CLAUDE_CONFIG_DIR` : confirmer que les skills/plugins utilisateur ne fuient pas et que le login abonnement fonctionne dans un config dir neuf.
- Les étoiles et SHA de `contestants.yaml` doivent être relus le jour du snapshot.

---

## Lot 1 : squelette du repo 🤖 (½ jour)

- Fusionner `PRD.md` dans la branche de travail.
- Arborescence PRD §7 : `tasks/`, `judge/`, `scripts/`, `runs/`, `outputs/`, `results/` (avec `.gitkeep`).
- `LICENSE` (MIT), `config.yaml` (modèles, runs/tâche = 3, timeout, max turns, budget cap, seuils garde-fous 3×), `Makefile` (`bench`, `pilot`, cibles par étape), `pyproject.toml` / `requirements.txt` (pyyaml, pandas, numpy, matplotlib, httpx).
- README provisoire avec les 11 titres fixes du PRD §6.3 et la mention de non-conflit d'intérêts.

**Sortie :** repo navigable, `make help` liste les étapes.

## Lot 2 : protocole (Étape 0 du PRD) 🤖 + 👤

1. **`contestants.yaml`** 🤖 : pour les 10 repos, URL, SHA figé, étoiles au snapshot, chemin d'install Claude Code (lu dans chaque README), sous-ensemble PM fichier par fichier pour #1, #2, #6, carte de couverture des 12 tâches (à partir des descriptions de skills). 👤 relit.
2. **12 briefs** 🤖 : 300–600 mots, entreprises fictives, données synthétiques, aucune mention de skill/framework. T02 exige 6 transcriptions d'entretien synthétiques (le plus long à produire) ; T11 exige un PRD imparfait à critiquer.
3. **12 rubriques** 🤖 : 8 critères binaires chacune, même forme que T12. 👤 relit (les rubriques ne bougent plus après le run).
4. **Prompts juge** 🤖 : `judge/pairwise_prompt.md` (A/B aveugle, verdict structuré JSON), `judge/rubric_prompt.md` (8 booléens + justification courte). Température 0.
5. **Held-out** 👤 : déplacer les 2 briefs retenus dans un repo privé ; le runner les lit via un chemin configurable.
6. **Publication + notification** 👤 : commit public du protocole, puis message aux 10 mainteneurs (🤖 peut rédiger le modèle de message).

**Sortie :** méthodologie publique, figée par un tag git `protocol-v1`.

## Lot 3 : harnais d'exécution 🤖 (2–3 jours)

1. **`scripts/setup_arm.sh`** : crée `arms/<arm>/config/` (= `CLAUDE_CONFIG_DIR`), installe le repo au SHA figé selon son README (ou copie le sous-ensemble PM dans `skills/`), n'y met ni hooks, ni mémoire, ni CLAUDE.md. Baseline = config vide. Vérifie l'install par un run « hello » et la lecture de `system/init`.
2. **`scripts/run.py`** :
   - boucle arms × tâches × n, dossier de travail vide neuf par run ;
   - `claude -p "<brief>" --output-format stream-json --verbose --model <ID> --max-turns <N>` (+ `--max-budget-usd` si effectif), timeout wall-clock ;
   - écrit `runs/<edition>/<arm>/<task>/<n>.jsonl` et la réponse finale dans `outputs/.../<n>.md` ;
   - **reprise** : état sur disque (un run est fait si son `.jsonl` contient un `result` valide) ; détection des événements de limite d'usage → pause, attente, reprise ; run interrompu = rerun, pas échec ;
   - rejette et relance les runs dont `system/init` ne liste pas le repo attendu.
3. **`scripts/parse_logs.py`** : `.jsonl` → `runs.csv` (skills chargés, skills invoqués via `Skill` + `Read` sur `SKILL.md`, tokens in/out, coût « API-equivalent », latence runner vs `result`, tours, flag d'échec et raison).
4. **Tests unitaires** sur des `.jsonl` d'exemple (fixtures) pour le parser et la logique de reprise.

## Lot 4 : jugement et synthèse 🤖 (2 jours)

0. **Dépendance : `evalblink` V1.1** (mode comparaison à l'aveugle avec ordre inversé, commande `calibrate`), à livrer dans le repo `evalblink` avant le Lot 6. Version épinglée dans `requirements.txt`.
1. **`scripts/judge.py`** (fine couche autour d'`evalblink` : génère ses fichiers YAML/JSONL à partir des sorties, lance, relit ses résultats) : appairage run *n* repo ↔ run *n* baseline ; 2 appels par paire (ordre inversé) → victoire / défaite / égalité ; notation rubrique 0–8 par sortie ; log `judge_calls.csv` (tokens, USD facturé) ; cache par hash d'entrée pour ne jamais repayer un appel ; clé OpenRouter lue en variable d'environnement.
2. **`scripts/summarize.py`** : win rate = (V + ½ É) / paires, intervalle par bootstrap sur les runs ; « bat Claude seul » si borne basse > 50 % ; égalités quand intervalles chevauchants ; trigger rate, couverture, win rate sur runs déclenchés seulement ; flags garde-fous > 3× baseline ; Tables 1–4 dans `summary.md` ; `eval_cost.csv` ; injection de la Table 1 dans le README entre balises.
3. **`scripts/plots.py`** : les 4 figures du PRD §6.2 (SVG + PNG). La charte graphique d'Alex est à fournir 👤 ; à défaut, palette neutre remplaçable.
4. Tests sur données synthétiques (CSV factices) pour valider calculs, intervalles et règle d'égalité.

## Lot 5 : pilote (Étape 1 du PRD) 👤 + 🤖

- 👤 lance `make pilot` sur sa machine (login abonnement Claude requis : impossible depuis ce conteneur cloud sans ce login) : T01 + T12 × baseline, #3, #4 × 3 runs = 18 runs.
- 🤖 analyse les logs : parsing OK, skills détectés, coût et temps réels par run, nombre de runs par fenêtre d'usage, `--max-budget-usd` effectif ou non, prix réel d'un appel juge.
- **Sortie :** estimation chiffrée de la durée calendaire des 396 runs et du budget juge (~720 appels pairwise + 396 rubrique + calibration). Si trop cher : passer à 2 runs/tâche avant de toucher tâches ou repos.

## Lot 6 : calibration du juge (Étape 2) 👤 + 🤖

- 🤖 construit un outil de labellisation simple (page HTML ou CLI) présentant 30 paires aveugles tirées du pilote.
- Mesure de l'accord via `evalblink calibrate`.
- 👤 labellise les 30 paires.
- 🤖 mesure l'accord juge/humain ; si < 80 %, révise rubrique ou prompt et re-mesure. Publie `judge/calibration/` (labels + rapport).

## Lot 7 : run complet (Étape 3) 👤

- 👤 `make bench EDITION=2026-12` sur plusieurs jours (reprise automatique).
- 🤖 suivi : runs invalides relancés, jugement, génération de `runs.csv`, `pairs.csv`, `judge_calls.csv`, `eval_cost.csv`, `summary.md`.

## Lot 8 : tables, revue mainteneurs, visuels, lancement (Étapes 4–5)

- 🤖 README final (11 sections, exemple de notation commenté, sans jargon), Tables 1–3.
- 👤 envoi des résultats individuels aux mainteneurs, fenêtre de réponse d'une semaine ; corrections factuelles → rerun de l'arm.
- 🤖 4 figures ; 🤖 brouillons du post LinkedIn et de l'article ; 👤 publication avec logs bruts.

## Lot 9 : rééditions (Étape 6)

- `results/<edition>/` par édition, re-classement des 10 repos, rerun à chaque sortie de modèle majeur ou par trimestre. Édition 2 envisagée : modèle exécuteur moins cher.

---

## Calendrier cible (aligné sur les métriques du PRD)

| Semaine | Lots | Jalon |
| --- | --- | --- |
| S1 | 0, 1, 2, 3, début 4 | Protocole publié ; pilote lancé et chiffré |
| S2 | 4, 6 | Juge calibré ≥ 80 % |
| S3 | 7 | Run complet terminé et jugé |
| S4 | 8 | Résultats v1 publiés |

## Ce qui ne peut pas tourner depuis ce conteneur

- Les runs exécuteur (login abonnement Claude d'Alex) : à lancer en local, ou en connectant la machine d'Alex à la session.
- Les appels juge : nécessitent une clé OpenRouter (à fournir via variable d'environnement, jamais commitée).
- La labellisation humaine, les notifications aux mainteneurs et la publication.

## Prochaine étape proposée

Trancher D1–D7, puis enchaîner Lots 1 → 3 en autonomie (squelette, `contestants.yaml`, 12 briefs, 12 rubriques, prompts juge, harnais) pour que le pilote soit prêt à lancer.
