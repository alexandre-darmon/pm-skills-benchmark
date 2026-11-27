# pm-skills-benchmark : plan d'exécution

Source : `PRD.md` v1.2. Ce plan découpe le PRD en lots livrables, dans l'ordre, avec ce qui peut être fait en autonomie et ce qui demande une action d'Alex.

Légende : 🤖 faisable par Claude dans le repo · 👤 action d'Alex requise · ⛔ bloquant pour la suite

---

## Décisions prises (24 novembre 2026)

| # | Sujet | Décision |
| --- | --- | --- |
| A1 | Moteur d'exécution | `claude plugin eval` (Claude Code ≥ 2.1.269) fait tourner chaque run dans une session `claude -p` isolée. Le harness ne relance pas d'agent lui-même. |
| A2 | Outillage | Le harness est dérivé des scripts d'évaluation d'`ai-pm-skills` (`run_evals.py`, `routing_eval.py`, `judge_answers.py`, `openrouter.py`, `human_rating.py`, `eval_stats.py`), rendus génériques. Annoncé dans le README. |
| A3 | `evalblink` | Non utilisé. Ses modifications V1.1 sont abandonnées (patch conservé hors repo). |
| A4 | Structure | Le code générique vit dans `harness/` (rien de propre au PM ni à un repo). Les données du benchmark (tâches, grilles, liste des repos) vivent à part. Licence MIT. |
| A5 | Repo séparé pour le harness | Pas maintenant. Extraction après publication si au moins un signal : `ai-pm-skills` migre dessus, des mainteneurs ou équipes demandent l'outil, ou une édition sur un autre métier est lancée. |
| A6 | Unité testée | Le repo tel qu'il est distribué, installé selon son README, limité à son périmètre PM. Hooks et sous-agents en font partie. |
| A7 | Plugin proxy | Un repo sans plugin est emballé dans un plugin généré : seul un `plugin.json` est ajouté, le contenu reste identique octet pour octet au commit figé. Script et manifestes publiés. |
| A8 | Composants non testables | Commandes `/nom` : non testées (l'agent ne les tape pas), dit dans les limites. Serveurs MCP : désactivés par défaut, décision par repo dans `contestants.yaml`. |
| A9 | Référence sans skill | Générée une fois par tâche et par run (3 runs), mise en cache, réutilisée pour tous les repos tant que modèle, version de Claude Code et tâches ne changent pas. |
| A10 | Mesure principale | Grille stricte de 10 critères, note sur 10, chaque réponse jugée seule et à l'aveugle ; un critère ne compte que si le juge cite le passage qui le prouve et que la citation est bien dans la réponse. Le classement se fait sur le gain par rapport à Claude seul (points sur 10, intervalle sur tâches puis runs). La comparaison deux à deux est arrêtée (secondaire, plus chère, plus sensible à la longueur et à la position) ; elle reste dans le code, désactivée par défaut. Pas de tournoi. Pour l'instant le juge tourne sur le compte Claude (Opus 5.5) ; une passe avec des juges d'autres fournisseurs (OpenRouter, Jev) est prévue avant publication, chacun dans son dossier de résultats. |
| A11 | Bras « skills seuls » | Optionnel, en annexe, uniquement pour les repos qui contiennent plus que des skills. Reporté à l'édition 2 si le budget est serré. |

## Enseignements du test du 24 novembre

Test : `claude plugin eval` sur le plugin `pm-execution` de `phuryn/pm-skills`, tâche PRD, 1 run par bras, juge Haiku.

1. **Ça marche sur un repo tiers.** Le skill `create-prd` s'est déclenché ; 2 min et 0,23 $ (estimation au prix de l'API) pour les deux runs.
2. **Une grille réussi/échoué ne départage pas.** Les deux bras passent, écart = 0. D'où une note sur 10 avec des critères stricts plutôt qu'un seuil, et la vérification des critères qui ne séparent pas les bras (reprise d'`ai-pm-skills`).
3. **Les réponses sont récupérables** (champ `evidence` du JSON, ou le journal détaillé avec `--keep-temp`). Les tokens ne sont pas dans le JSON : on les lit dans les journaux.
4. **Fuite d'information** : dans le sandbox, l'agent avec skill a voulu écrire un fichier, n'a pas pu, et l'a écrit dans sa réponse. Les tâches demandent donc la réponse dans la conversation, et le juge reçoit une version nettoyée de toute mention de skill ou de fichier.
5. **Un repo n'est pas un plugin** : phuryn en contient 9. Le harness construit un plugin proxy qui regroupe le périmètre PM.

## Avancement (24 novembre, soir)

- ✅ Harness complet dans `harness/` : construction des bras (plugins copiés tels quels ou plugin proxy), exécution via `claude plugin eval` avec reprise, lecture des traces, anonymisation, juge à l'aveugle deux passes (Claude sur le compte, OpenRouter prêt), statistiques, synthèse, calibration humaine.
- ✅ CI : ruff (lint et format), 84 tests hors ligne sur Python 3.10 à 3.13, validation des données (`harness check --offline`).
- ✅ `contestants.yaml` : les 10 repos à des commits figés, périmètre PM, composants, carte de couverture.
- ✅ 12 tâches écrites (T02 à T11 en brouillon, à relire avant le gel).
- ✅ Run de développement : T01 × référence, phuryn, deanpeters × 3 runs, jugé par Opus 5.5 sur le compte Claude. Rapport : `docs/dev-runs/2026-11-24-T01.md`.
- ✅ Relecture adversariale du harness : 25 défauts confirmés, tous corrigés et testés.
- ✅ (24 novembre, nuit) Passage à la grille seule notée sur 10 : gain par rapport à Claude seul comme mesure principale, comparaison deux à deux désactivée, calibration humaine critère par critère, figures refaites autour du gain.
- 🔄 Réécriture des 12 tâches : briefs complexes et grilles strictes à 10 critères dont un d'intégrité (T01 à T04 faits).
- Prochaines étapes : finir les grilles (T01 saturait à 8/8 avec l'ancienne grille), geler le protocole, lancer le pilote (T01, T12), puis une passe de juges d'autres fournisseurs (OpenRouter, puis Jev une fois son adaptateur écrit).

## Points à vérifier au pilote

- Le déclenchement est-il le même entre un repo copié dans `.claude/skills/` et le même repo emballé en proxy ? (seul écart attendu : le préfixe `plugin:skill`)
- Les hooks d'un plugin tournent-ils dans `claude plugin eval` comme dans une session normale ?
- Combien de runs tiennent dans une fenêtre d'usage de l'abonnement ? → durée calendaire du run complet.
- Prix réel d'un appel au juge OpenRouter → budget juge.
- Un run coupé par une limite d'usage est bien détecté et relancé, jamais compté.

---

## Décisions encore ouvertes 👤

| # | Décision | Proposition |
| --- | --- | --- |
| D1 | Modèle exécuteur | Le modèle par défaut de l'abonnement, ID exact figé dans `config.yaml` |
| D2 | Juge non-Claude | Choisi au pilote entre 2 candidats OpenRouter (prix, disponibilité) |
| D3 | Sous-ensemble PM de `mohitagw15856/pm-claude-skills` | 🤖 propose une liste fichier par fichier, 👤 valide |
| D4 | Briefs gardés privés | 2 sur 12 dans un repo privé (proposition : T04 et T08) |
| D5 | Description du repo GitHub | « Does installing a PM skills repo make Claude better? Blind, task-based benchmark of the 10 most-starred repos » |

---

## Lots

### Lot 1 : squelette 🤖
`harness/` (paquet Python), `config.yaml`, `Makefile` (`test`, `pilot`, `bench`), `LICENSE`, README provisoire (11 titres du PRD §6.3), tests.

### Lot 2 : protocole 🤖 + 👤
1. `contestants.yaml` : URL, commit figé, étoiles au relevé, mode d'installation (plugin, marketplace, skills seuls), périmètre PM, composants présents (hooks, sous-agents, commandes, MCP), couverture des 12 tâches. 👤 relit.
2. 12 tâches au format `claude plugin eval` : `tasks/<id>/prompt.md` (brief) et `tasks/<id>/rubric.md` (10 critères, dont un d'intégrité). Pilote d'abord : T01 et T12. Les mainteneurs peuvent relancer une tâche chez eux avec la commande officielle.
3. Prompts du juge (`judge/rubric_prompt.md` ; `judge/pairwise_prompt.md` pour le diagnostic optionnel).
4. 👤 publication du protocole (tag `protocol-v1`) et message aux mainteneurs.

### Lot 3 : harness d'exécution 🤖
1. `harness/arms.py` : récupère chaque repo au commit figé, applique le périmètre PM, construit le plugin (le sien ou un proxy). La référence est un plugin vide.
2. `harness/suites.py` : génère la suite `claude plugin eval` d'un bras à partir des tâches (un cas par tâche, critère de déclenchement inclus).
3. `harness/run.py` : lance `claude plugin eval --ablation none` par bras, avec `--keep-temp`, modèle figé, plafond de coût ; reprend là où il s'est arrêté ; relance les runs tombés sur une limite d'usage.
4. `harness/traces.py` : lit chaque journal détaillé → réponse finale, skills invoqués (outil `Skill` et lectures de `SKILL.md`), sous-agents appelés, tokens, tours, durée.
5. Sorties : `runs/<edition>/…` (journaux bruts), `outputs/<edition>/<arm>/<task>/<n>.md`, `results/<edition>/runs.csv`.

### Lot 4 : jugement et synthèse 🤖
1. `harness/blind.py` : retire des réponses les mentions de skills, de plugins et de chemins de fichiers.
2. `harness/judge.py` : note sur grille stricte 0 à 10 (citation vérifiée par critère), un appel par réponse ; comparaison deux à deux en option ; juge Claude sur le compte, OpenRouter ou Jev (modèle figé, fournisseurs qui ne gardent pas les prompts), cache, `judge_calls.csv`.
3. `harness/stats.py` : gain par rapport à Claude seul, intervalles à 95 % par rééchantillonnage des tâches puis des runs de chaque bras, verdict seulement à partir de 3 tâches, égalité quand les intervalles se chevauchent.
4. `harness/summarize.py` : `summary.md` (Tables 1 à 6 et section « skills forcés »), `eval_cost.csv`, alertes coût et latence au-delà de 3× la référence, injection de la Table 1 dans le README.
5. `harness/plots.py` : les 4 figures, et une 5e (skills forcés) quand un bras forcé existe.

### Lot 5 : pilote 👤 + 🤖
T01 et T12 × (référence, phuryn, deanpeters) × 3 runs. 👤 le lance sur sa machine avec son abonnement (ou 🤖 ici si les identifiants de la session suffisent). 🤖 analyse et chiffre le run complet.

### Lot 6 : calibration du juge 👤 + 🤖
Feuille de 20 réponses à l'aveugle, tous bras confondus (repris de `human_rating.py`) ; 👤 marque chaque critère atteint ou non (200 décisions), 🤖 mesure l'accord critère par critère (≥ 80 %), le kappa et le sens des erreurs du juge (trop indulgent ou trop sévère).

### Lot 7 : run complet 👤
`make bench EDITION=2026-12`, sur plusieurs jours.

### Lot 8 : publication
README final, une semaine de relecture par les mainteneurs, figures, post et article.

### Lot 9 : rééditions
À chaque nouveau modèle majeur ou chaque trimestre.

---

## Ce qui ne peut pas tourner sans Alex
- Les runs complets sur son abonnement Claude (ou une session connectée à sa machine).
- Les appels au juge : clé OpenRouter à fournir (variable d'environnement, jamais commitée).
- L'étiquetage humain, les messages aux mainteneurs, la publication.

---

## Pilote automatique (demandé par Alex le 24 novembre, 22 h)

Consigne : travailler en autonomie jusqu'au run complet ; reprendre seul après chaque limite d'usage (tâche planifiée toutes les 3 h dans cette session, plus une reprise à l'heure du reset). Un repo ajouté plus tard ne doit faire tourner que ses propres runs.

| # | Étape | État |
| --- | --- | --- |
| P1 | Récupérer la réécriture des 12 tâches (briefs complexes, 10 critères dont un d'intégrité), vérifier qu'elles se chargent, commit | ✅ fait (T09 C9 compté par le harness) |
| P2 | Revue adversariale du harness (4 dimensions) : corriger les défauts confirmés | ✅ 23 défauts corrigés et testés |
| P3 | Revue de code exhaustive (toutes les dimensions restantes, jusqu'à ne plus rien trouver) : corriger | ✅ 33 constats corrigés (isolation de l'environnement, intervalles, critère d'intégrité en absence, citations, etc.) ; 156 tests |
| P4 | PM Index /100 dans la synthèse ; ajout incrémental de repos (seuls les nouveaux bras tournent) documenté et testé | ✅ fait (`make add-repo ID=…`) |
| P5 | Visuels à la charte d'Alex (Geist, encre #0A0A0A, violet #8C52EE, fonds #F4F2F5, texte vectorisé comme ai-pm-skills) ; carte des tâches du rouge au vert, gris clair au centre | ✅ fait (`make fonts`, bannière du README) |
| P6 | Étalonnage (édition séparée 2026-12-cal, pour ne pas biaiser la référence) : Claude seul sur les 12 tâches × 3 runs ; grilles durcies tâche par tâche sur ces réponses ; re-jugement ; test-retest du juge ; feuille de calibration humaine préparée pour Alex | ✅ grilles gelées (a5c8b74) : Claude seul passe de 6,9 à 4,3/10 (3,3 à 5,0 selon la tâche), le critère d'intégrité tombe sur les pièges des briefs ; test-retest du juge sur 14 réponses : 98,6 % des critères identiques (kappa 0,97), aucun score ne bouge ; audit indépendant des grilles avant jugement (16 corrections sur 34 constats, `docs/rubric-audit-2026-12.md`) ; la feuille humaine sera tirée sur l’édition 2026-12 jugée |
| P7 | Run complet, édition 2026-12, les 11 bras (référence comprise, runs neufs) × 12 tâches × 3 runs : `python3 -m harness run` (journal `.cache/logs/edition-run-*.log`) ; après une limite d'usage (code 3), relancer la même commande ; puis `harness judge`, `harness judge --retest 2 --first-runs 1`, `harness retest`, `harness summarize --readme` | ✅ 396/396 runs valides (Claude Code 2.1.331), 396 réponses jugées, test-retest sur 132 réponses (95 %, kappa 0,90), synthèse et README publiés le 25/11 : 1 repo sur 10 bat Claude seul (mohitagw15856, +9, robuste à Bonferroni) |
| P8 | Rapport à Alex, désactivation de la tâche planifiée | ✅ fait le 25/11 ; reste à Alex : remplir la feuille de calibration humaine (`results/2026-12/judges/claude-opus-5-5/calibration/sheet.md`, sans ouvrir `key.json`), puis `python3 -m harness calibrate score` et `python3 -m harness summarize --readme` |
| P9 | Diagnostic « skills forcés » (demandé par Alex le 25/11) : chaque repo, tel qu'installé, avec ses skills associés aux tâches dans `contestants.yaml` forcés par une phrase avant le brief, sur ces tâches seulement (93 couples repo × tâche, 279 runs) : `python3 -m harness run --forced` ; après une limite d'usage (code 3), relancer la même commande ; puis `harness judge`, `harness summarize --readme`, PR | ✅ 279/279 runs valides (Claude Code 2.1.331), skill forcé chargé dans les 279 ; audit (5 auditeurs + vérification) : bras proxy rendus identiques octet pour octet (69 runs refaits), masquage renforcé (59 des 279 réponses forcées, 0 des 396 réponses du classement touchée), coût de la Table 1 séparé, intervalle des repos à moins de 3 tâches marqué ; revue finale (4 angles, 15 constats corrigés : règles de masquage resserrées sans effet sur les verdicts, figure 4 sans étiquettes superposées, figure 3 en annexe faute de garde-fou franchi comme le prévoit le PRD, PRD §6 remis à jour) ; résultats : forcés, les repos gagnent de −0,7 à +8 sur Claude seul, seul mohitagw15856 bat Claude seul à 95 % (+5), aucun à Bonferroni ; forcer change le gain de −5 à +5 (+0,3 en moyenne), jamais au-delà du bruit sur ce jeu de runs (le premier jeu, écarté, donnait refoundai +11 [+7, +15] et Digidai −6 [−11, −0,4]) ; PR ouverte |
| P10 | Lisibilité et partage (demandé par Alex le 26/11) : logo en bas à droite de chaque visuel ; Table 1 sans rang (groupes par verdict, Claude seul en ligne de référence, 7 colonnes, Table 1b pour coûts et latences) ; figures 1, 2, 4 et 5 refaites ; carte verdict partageable (pas de podium : un seul repo se distingue) ; nouvelles figures étoiles/gain et gain par tâche ; conclusion du README ; schéma de méthode : calibration humaine marquée « en attente » | ✅ revue indépendante (lecteur PM, data-viz, statistique) puis implémentation ; aucun verdict ni chiffre publié ne change |
| P11 | Vérifier la méthode (demandé par Alex le 26/11) : second juge Jev (`typesafe/jev-1.14`, OpenRouter) sur les 675 réponses ; sous-note « qualité PM » (3 critères par tâche dans `quality.md`, écrits à partir des briefs seuls, audités, figés avant jugement, `harness judge/summarize --rubric quality`) jugée par Claude et Jev ; lecture sans les 8 critères qu'aucune réponse n'atteint | ✅ Jev : accord 77 % (kappa 0,55), aucun repo ne bat Claude seul, mohitagw15856 toujours premier (+5) ; qualité PM : aucun repo installé ne bat Claude seul, forcés +4 à +5 en moyenne, Digidai +19 (Claude) / +18 (Jev), net même tenu ensemble ; sans les 8 critères : gains à ±0,4 près. Coût réel : 0,36 $ (Jev) |
| P12 | Calibration humaine abandonnée (Alex, 27/11 : trop longue, on n'en parle plus) : remplacée par un contrôle à l'aveugle par un juge Google (`google/gemini-3.8-flash`, 0,34 $) : 28 des 30 critères validés par le juge Claude confirmés, accord 93 % (kappa 0,86) avec Claude et 77 % avec Jev sur les critères qualité ; mentions de la calibration humaine retirées (README, PRD, figures) ; `judge.human_calibration: false` | ✅ |
| P13 | Troisième juge sur la question du titre (Alex, 27/11) : Gemini sur Claude seul et mohitagw15856 (72 réponses ; limite de sortie portée à 16 000 tokens après 56 réponses tronquées) | ✅ Gemini : +9 [+2, +17], meilleur à 95 %, pas à Bonferroni [−0,7, +20] ; 2 juges sur 3 voient la victoire, seul Claude la garde tenue ensemble. Contrôle Digidai (sous-note qualité, Gemini sur Claude seul, Digidai installé et forcé, 102 réponses) : forcer fait gagner +16 [+3, +27], net à 95 % comme avec Claude (+19) et Jev (+18). Coût : Gemini 4,99 $ (dont 0,34 $ pour le contrôle, 1,57 $ pour Digidai) |

Règles : une exécution arrêtée sur une limite d'usage (code 3) se relance telle quelle ; si Claude Code a été mis à jour sur la machine (refus « Claude Code is X but edition … ran on Y »), `make claude-pinned` réinstalle la version de l'édition dans `.cache/` et `harness run` / `harness judge` l'utilisent d'eux-mêmes ; un run déjà valide n'est jamais refait (empreintes tâche, bras, exécuteur). Commit et push sur `claude/gracious-newton-2ztfcr` après chaque étape.
