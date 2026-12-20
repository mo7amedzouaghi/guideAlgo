# Guide d'Algorithmique

Site statique (même charte que `guideSTI`) : convention d'algorithmique et implémentation Python, de la 2ème année au Bac.

## Contenu
- `index.html`, `niveau-2.html`, `niveau-3.html`, `niveau-4.html` : notions par niveau (algorithme ↔ Python)
- `referentiel.html` : tableau filtrable de tous les éléments
- `erreurs.html` : erreurs fréquentes avec la forme conforme

## Modifier
Les données sont dans `_source/convention/elements.json`. Après modification : `python3 _source/build.py` régénère toutes les pages.

## Mise en ligne (GitHub Pages)
Settings → Pages → Deploy from a branch → `main` / racine.

## Sources
- Conventions algorithmiques 2024-2025 (référence)
- Conventions algorithmiques & implémentation en Python (2021-2022) : Python et points absents de la 2024
- Aides pédagogiques 2024-2025 (Bac SI) et 2026 (2ème, 3ème)

## Capsules vidéo
Les vidéos sont dans `assets/capsules/` ; la liste est `CAPS` dans `_source/build.py`. Les QR codes des livres pointent vers `capsules.html#identifiant`.
