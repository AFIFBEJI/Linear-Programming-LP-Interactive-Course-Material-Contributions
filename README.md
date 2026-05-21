# Video pédagogique sur la méthode du simplexe

Ce projet contient un script `Manim` de haute qualité pour générer une vidéo expliquant la méthode du simplexe pas à pas, en français, avec une approche pensée pour les débutants.

## Contenu

- `simplex_video.py` : script principal de génération vidéo
- `requirements.txt` : dépendances Python minimales

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Rendu en haute qualité

```powershell
manim -pqh simplex_video.py SimplexIntroScene
manim -pqh simplex_video.py SimplexWhyScene
manim -pqh simplex_video.py StandardFormScene
manim -pqh simplex_video.py FirstTableauScene
manim -pqh simplex_video.py PivotChoiceScene
manim -pqh simplex_video.py RowOperationsScene
manim -pqh simplex_video.py OptimalityScene
manim -pqh simplex_video.py ConclusionScene
```

## Rendu d'une scène unique très haute résolution

```powershell
manim -p --quality k simplex_video.py PivotChoiceScene
```

## Rendu de toutes les scènes

Si vous voulez produire toutes les scènes d'un coup, vous pouvez lancer les commandes ci-dessus l'une après l'autre, puis assembler les vidéos si besoin dans un logiciel de montage.

Ou plus simplement :

```powershell
.\render_all.ps1
```

## Notes

- Le script est pensé pour un fond clair, des contrastes nets et des tableaux lisibles.
- Les animations sont volontairement pédagogiques : chaque étape est isolée, expliquée et mise en évidence.
- Vous pouvez facilement adapter le problème d'exemple dans `simplex_video.py`.
