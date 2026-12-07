# Checkpoint A - Jules594

## Identité

- GitHub username : @Jules594
- Équipe : g02-t67

## Travail réalisé

- TD04 : ajout de `get_first_date()` et `get_last_date()` dans `src/main.py`
  (commit `2293403`).
  Ce commit a été poussé directement sur `main`, sans branche ni PR,
  et son message (« chore: add checkpoint a evidence for Jules ») ne
  correspond pas à son contenu. j'ai commis une erreur mais sans concequence
- TD05 : branche `docs/how-to-run`, commit `85929a6`
  (section « How to run » dans le README + nom complet dans TEAM.md).
  PR #7 relue et approuvée par Ilyas, puis fusionnée dans `main` (merge `349c669`).

## Preuves

- `01_terminal_python.png` : `pwd`, `ls` et exécution de `python src/main.py`
- `02_git_status_log.png` : `git status` et `git log --oneline`
- `03_branch_merge.png` : `git branch`, `git branch --merged` et
  `git log --oneline --graph --decorate --all`

## Remarque

La branche `docs/how-to-run` avait été supprimée sur GitHub après la fusion
de la PR #7. Je l'ai recréée en local sur le commit `85929a6`
(`git branch docs/how-to-run 85929a6`) pour capturer la preuve :
`git branch --merged` confirme qu'elle est intégrée dans `main`.