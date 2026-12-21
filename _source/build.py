#!/usr/bin/env python3
"""Génère le site guideAlgo à partir de _source/convention/elements.json."""
import json, html, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "_source/convention/elements.json"), encoding="utf-8"))
esc = html.escape
NAV = [("index.html","Accueil",""),("niveau-2.html","2ème année","m2"),("niveau-3.html","3ème année","m3"),
       ("niveau-4.html","Bac (4ème)","m4"),("capsules.html","Capsules vidéo",""),("referentiel.html","Référentiel",""),("erreurs.html","Erreurs","")]

def page(fn, titre, corps, niv=""):
    nav = "".join('<a href="%s" class="%s"%s>%s</a>' % (h, c, ' aria-current="page"' if h == fn else "", l) for h, l, c in NAV)
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(titre)} — Guide d'Algorithmique</title>
<meta name="description" content="Convention d'algorithmique et implémentation Python du programme tunisien, de la 2ème année au Bac.">
<link rel="icon" href="assets/flag.png"><link rel="stylesheet" href="assets/vendor/fonts.css"><link rel="stylesheet" href="assets/style.css">
</head><body class="{niv}" id="haut">
<header class="barre"><div class="barre-in"><a class="marque" href="index.html"><span class="marque-logo">Algo</span><span class="marque-txt">Guide d'Algorithmique<small>Convention et implémentation Python</small></span></a>
<button class="burger" type="button" aria-expanded="false" aria-label="Ouvrir le menu">Menu</button><nav class="menu" aria-label="Navigation principale">{nav}</nav></div></header>
<main>{corps}</main>
<footer class="pied"><div class="pied-in"><div><h4>Guide d'Algorithmique</h4><p>Référence pour les enseignants : syntaxe algorithmique, implémentation Python et erreurs fréquentes, de la 2ème année au Bac.</p><p>Conçu par <span class="signature">Zouaghi Mohamed</span>, professeur d'informatique.</p></div>
<div><h4>Programme</h4><a href="niveau-2.html">2ème année</a><a href="niveau-3.html">3ème année</a><a href="niveau-4.html">Bac</a><a href="referentiel.html">Référentiel</a></div>
<div><h4>Voir aussi</h4><a href="capsules.html">Capsules vidéo</a><a href="erreurs.html">Erreurs fréquentes</a><a href="https://mo7amedzouaghi.github.io/guidesti/" target="_blank" rel="noopener">Guide du Programme STI</a></div></div>
<div class="pied-bas">Guide d'Algorithmique · En cas de doute, la convention officielle fait foi.</div></footer>
<script src="assets/app.js"></script></body></html>''')

def bandeau(pastille, h1, chapeau, faits):
    return f'<section class="bandeau"><div class="bandeau-grille" aria-hidden="true"></div><div class="bandeau-in"><span class="pastille-niveau">{pastille}</span><br><h1>{h1}</h1><p class="chapeau">{chapeau}</p><div class="bandeau-faits">{"".join("<span>%s</span>" % f for f in faits)}</div></div></section>'

import re as _re
KW_ALGO = r"\b(Algorithme|ALGORITHME|Début|DEBUT|Fin|FIN|Si|Alors|Sinon|FinSi|Selon|Fin Selon|Pour|de|à|Faire|Fin Pour|Tant que|Fin Tant que|Répéter|Jusqu'à|Retourner|Procédure|Fonction|Et|Ou|Non|Div|Mod|Lire|Ecrire|Ecrire_nl|Écrire|Écrire_nl|Lire_ligne|Lire_Ligne|Ouvrir|Fermer|Fin_fichier|Fin_Fichier|Pas|Nouveau type|TDNT|TDO|Enregistrement|Tableau)\b"
KW_PY = r"\b(def|return|if|elif|else|for|in|while|import|from|as|global|and|or|not|try|except|match|case|True|False)\b"
def colorer(txt, lang):
    t = esc(txt); out = []
    for ligne in t.split("\n"):
        c = ""
        m = _re.search(r"(#.*|\{[^}]*\})$", ligne) if lang in ("Python", "Algo") else None
        if m and (lang == "Python" and m.group(0).startswith("#") or lang == "Algo" and m.group(0).startswith("{")):
            c = '<span class="tk-cm">' + m.group(0) + "</span>"; ligne = ligne[:m.start()]
        ligne = _re.sub(r"(&quot;.*?&quot;)", r'<span class="tk-st">\1</span>', ligne)
        parts = _re.split(r'(<span class="tk-st">.*?</span>)', ligne)
        for k in range(0, len(parts), 2):
            x = parts[k]
            x = _re.sub(r"\b(\d+(?:\.\d+)?)\b", r'<span class="tk-nb">\1</span>', x)
            x = _re.sub(KW_PY if lang == "Python" else KW_ALGO, r'<span class="tk-kw">\1</span>', x) if lang in ("Python", "Algo") else x
            if lang == "Algo": x = _re.sub(r"\b(Entier|Réel|Caractère|Booléen|Chaîne|Constante|Variable|vrai|faux)\b", r'<span class="tk-ty">\1</span>', x)
            parts[k] = x
        out.append("".join(parts) + c)
    return "\n".join(out)

def code(txt, lang):
    return f'<div class="code"><div class="code-tete"><span><span class="lang">{lang}</span></span><button class="copier" type="button">Copier</button></div><pre class="language-none"><code class="language-none">{colorer(txt, lang)}</code></pre></div>'

def notion(it):
    r = f'<div class="enc att"><b class="ico">!</b><span>{esc(it["r"])}</span></div>' if it["r"] else ""
    return (f'<article class="notion"><div class="notion-tete"><h3>{esc(it["e"])}</h3><span class="annexe-tag n{it["n"] if it["n"]<4 else 4}">{"Bac" if it["n"]==4 else str(it["n"])+"ème"}</span></div>'
            f'<div class="notion-corps"><p>{esc(it["d"])}</p><div class="versus"><div class="juste"><div class="etiq">Algorithme</div>{code(it["a"],"Algo")}</div>'
            f'<div class="juste"><div class="etiq">Python</div>{code(it["p"],"Python")}</div></div>{r}</div></article>')

def niveau(n):
    items = [i for i in D if i["n"] == n]
    cats = collections.OrderedDict()
    for i in items: cats.setdefault(i["c"], []).append(i)
    som = "".join(f'<li><a href="#c{k}">{esc(c)}</a></li>' for k, c in enumerate(cats))
    mods = "".join(f'<section class="module" id="c{k}"><div class="module-tete"><div><h2>{esc(c)}</h2></div></div>{"".join(notion(i) for i in v)}</section>' for k, (c, v) in enumerate(cats.items()))
    return f'<div class="page"><nav class="sommaire" aria-label="Sommaire"><h2>Sommaire</h2><ol>{som}</ol></nav><div class="contenu">{mods}</div></div>', len(items)

TITRES = {2: ("2ème année", "Les bases : objets, structures de contrôle et modules", "Types, Lire/Écrire, conditions, boucles Pour, Tant que et Répéter, procédures et fonctions."),
          3: ("3ème année", "Tableaux, enregistrements, tris et Qt Designer", "Matrices, enregistrements, recherches, tris, arithmétique et interfaces graphiques PyQt5."),
          4: ("Bac Sciences Informatiques", "Récursivité, fichiers et optimisation", "Fichiers texte et typés, tris par insertion et Shell, récursivité simple, suites, approximation, ListWidget et TableWidget.")}
for n in (2, 3, 4):
    corps, nb = niveau(n)
    p, h, c = TITRES[n]
    note = '<div class="page pleine"><div class="enc info"><b class="ico">i</b><div><p>Un élément introduit en 2ème reste utilisable en 3ème puis au Bac. Cette page ne liste que les <b>nouveautés</b> du niveau.</p></div></div></div>' if n > 2 else ""
    page(f"niveau-{n}.html", p, bandeau(p, h, c, [f"{nb} notions", "Algorithme ↔ Python"]) + note + corps, f"niv-{n}")

# Référentiel
data = json.dumps([{"c": i["c"], "e": i["e"], "d": i["d"], "a": i["a"], "p": i["p"], "n": i["n"], "r": i["r"]} for i in D], ensure_ascii=False)
open(os.path.join(ROOT, "assets/referentiel-data.js"), "w", encoding="utf-8").write("window.REF = " + data + ";")
open(os.path.join(ROOT, "assets/referentiel.js"), "w", encoding="utf-8").write('''(function(){var d=window.REF||[],q=document.getElementById("q"),l=document.getElementById("liste"),c=document.getElementById("compte"),n="";
var esc=function(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")};
var norm=function(s){return String(s).toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"")};
function r(){var t=norm(q.value.trim());var res=d.filter(function(i){if(n&&String(i.n)!==n)return false;return !t||norm(i.e+" "+i.d+" "+i.c+" "+i.a+" "+i.p).indexOf(t)!==-1});
c.textContent=res.length+" élément"+(res.length>1?"s":"");
l.innerHTML=res.length?'<div class="tableau-wrap"><table class="t ref"><thead><tr><th>Élément</th><th>Algorithme</th><th>Python</th><th>Niveau</th></tr></thead><tbody>'+res.map(function(i){return "<tr><td><b>"+esc(i.e)+"</b><div>"+esc(i.d)+"</div>"+(i.r?"<div><i>"+esc(i.r)+"</i></div>":"")+"</td><td><pre>"+esc(i.a)+"</pre></td><td><pre>"+esc(i.p)+"</pre></td><td>"+(i.n===4?"Bac":i.n+"ème")+"</td></tr>"}).join("")+"</tbody></table></div>":'<p class="enc info"><span>Aucun élément : s\\'il n\\'est pas dans le référentiel, ne l\\'enseignez pas.</span></p>'}
document.getElementById("niv").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;n=b.getAttribute("data-v");this.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});r()});
q.addEventListener("input",r);r()})();''')
corps = bandeau("Référentiel", "Référentiel de la convention", "Chaque élément de syntaxe, avec sa forme algorithmique et son implémentation Python. Filtrez et cherchez avant de distribuer un support.", [f"{len(D)} éléments", "2ème · 3ème · Bac"]) + '''<div class="page pleine"><div class="filtres" role="search"><input type="search" id="q" placeholder="Rechercher : FinSi, permut, pickle, global…" aria-label="Rechercher"><div class="puces" id="niv"><button type="button" data-v="" aria-pressed="true">Tous niveaux</button><button type="button" data-v="2" aria-pressed="false">2ème</button><button type="button" data-v="3" aria-pressed="false">3ème</button><button type="button" data-v="4" aria-pressed="false">Bac</button></div><span class="compteur" id="compte" aria-live="polite"></span></div><div id="liste"></div></div><script src="assets/referentiel-data.js"></script><script src="assets/referentiel.js"></script>'''
page("referentiel.html", "Référentiel", corps)

# Erreurs fréquentes
ERR = [("Fin de structure", "Fin Si\nFIN SI\nFIN_SI\nFinPour\nFinTantque\nFinSelon", "FinSi\nFin Pour\nFin Tant que\nFin Selon", "FinSi s'écrit en un seul mot ; les autres fins s'écrivent en deux mots. FinPour, FinTantque et FinSelon sont les formes de la convention 2021."),
 ("Affichage", "Afficher (\"Bonjour\")", "Écrire (\"Bonjour\")", "L'affichage se fait avec Écrire ; Écrire_nl ajoute un retour à la ligne."),
 ("Matrice", "M[i][j] ← 0", "M [i, j] ← 0", "Dans l'algorithme, l'indice d'une matrice est M [i, j] ; M[i][j] est la forme Python."),
 ("Indices", "Pour i de 1 à n Faire … T[i]", "Pour i de 0 à n-1 Faire … T[i]", "Les tableaux commencent à l'indice 0."),
 ("Tableau Python", "T = []\nT.append(x)", "from numpy import array\nT = array([int()] * N)", "Pas de liste ni d'append : un tableau déclaré avec numpy."),
 ("Incrémentation", "s += n", "s = s + n", "Pas d'opérateur += dans les codes du programme."),
 ("Pas de la boucle", "Pour i de 10 à 1 Faire", "Pour i de 10 à 1 [Pas = -1] Faire", "Un pas négatif doit être écrit ; en Python range(10, 0, -1)."),
 ("Arrondi", "round(x, 2)", "\"%.2f\" % x", "round à deux arguments n'est pas utilisé."),
 ("Test numérique", "ch.isnumeric()\nch.isdigit()", "ch.isdecimal()", "On utilise isdecimal, ni isnumeric ni isdigit."),
 ("Boucle infinie", "while True:\n    ...\n    if cond: break", "valide = False\nwhile not valide:\n    ...", "Ni break ni while True : on utilise un indicateur."),
 ("Parcours", "for x in T:", "for i in range(N):\n    x = T[i]", "Pas de for sur une séquence : range avec un indice."),
 ("Procédure", "def maj(s):\n    ...\n    return s", "def maj():\n    global s\n    ...", "Une procédure n'a pas de return : le résultat passe par global (@ dans l'algorithme)."),
 ("Fonction", "Retourner a, b", "Retourner a", "Une fonction renvoie un seul résultat simple. Pour plusieurs résultats, utiliser une procédure."),
 ("Pickle", "import pickle", "import pickle as pic", "L'alias pic est obligatoire."),
 ("Enregistrement", "e = {}", "E = dict(nom=str(), age=int())", "Un enregistrement se déclare avec dict(champ=type())."),
 ("Tri à bulles", "echange ← faux", "permut ← faux", "Le drapeau du tri à bulles se nomme permut.")]
mods = "".join(f'<article class="notion"><div class="notion-tete"><h3>{esc(t)}</h3></div><div class="notion-corps"><div class="versus"><div class="faux"><div class="etiq">✗ Incorrect</div>{code(f,"")}</div><div class="juste"><div class="etiq">✔ Conforme</div>{code(j,"")}</div></div><p>{esc(x)}</p></div></article>' for t, f, j, x in ERR)
page("erreurs.html", "Erreurs fréquentes", bandeau("Erreurs fréquentes", "Les erreurs qui reviennent dans les copies", "Chaque erreur est montrée avec la forme conforme à la convention.", [f"{len(ERR)} erreurs"]) + f'<div class="page pleine"><section class="module">{mods}</section></div>')


# Capsules vidéo (QR codes des livres : capsules.html#identifiant)
CAPS = [
 ("variables-types","2ème","Variables et types","Déclarer les objets et choisir le bon type.","Capsule_Variables_Types_2eme.mp4"),
 ("lire-ecrire","2ème","Lire et Écrire","Saisir une valeur et afficher un résultat.","Capsule_Lire_Ecrire_2eme.mp4"),
 ("quotient-reste","2ème","Quotient et reste (Div, Mod)","La division euclidienne, pas à pas.","Capsule_Quotient_Reste_2eme.mp4"),
 ("condition","2ème","La structure conditionnelle","Si … Alors … Sinon, et le Selon.","Capsule_Condition_2eme.mp4"),
 ("boucle-pour","2ème","La boucle Pour","Répéter un nombre connu de fois.","Capsule_Boucle_Pour_2eme.mp4"),
 ("tant-que","2ème","La boucle Tant que","Répéter tant qu'une condition est vraie.","Capsule_Tant_Que_2eme.mp4"),
 ("repeter-jusqua","2ème","La boucle Répéter … Jusqu'à","Exécuter d'abord, tester ensuite.","Capsule_Repeter_Jusqua_2eme.mp4"),
 ("tableau","2ème","Le tableau à une dimension","Déclarer, remplir et parcourir un tableau.","Capsule_Tableau_2eme.mp4"),
 ("tri-a-bulles","3ème","Le tri à bulles","Échanger les voisins jusqu'à ce que le tableau soit trié.","Capsule_Tri_a_Bulles_3eme.mp4"),
 ("matrice","3ème","La matrice","Lignes, colonnes et parcours par deux boucles.","Capsule_Matrice_3eme.mp4"),
 ("enregistrement","3ème","L'enregistrement","Regrouper des champs de types différents.","Capsule_Enregistrement_3eme.mp4"),
 ("recherche-sequentielle","3ème","La recherche séquentielle","Parcourir jusqu'à trouver x ou arriver à la fin.","Capsule_Recherche_Sequentielle_3eme.mp4"),
 ("recherche-dichotomique","3ème","La recherche dichotomique","Couper le tableau trié en deux à chaque étape.","Capsule_Recherche_Dichotomique_3eme.mp4"),
 ("tri-selection","3ème","Le tri par sélection","Chercher le minimum et le placer à sa position.","Capsule_Tri_Selection_3eme.mp4"),
 ("divisibilite","3ème","Les règles de divisibilité","Dernier chiffre, somme des chiffres, Mod et Div.","Capsule_Divisibilite_3eme.mp4"),
 ("bases","4ème (Bac)","Conversion entre bases","Divisions successives et schéma de Horner.","Capsule_Bases_Bac.mp4"),
 ("approximation","4ème (Bac)","Approximation par une suite","Calculer e avec une précision Epsilon.","Capsule_Approximation_Bac.mp4"),
 ("tri-insertion-recursif","4ème (Bac)","Le tri par insertion récursif","Trier le début, puis insérer le dernier élément.","Capsule_Tri_Insertion_Recursif_Bac.mp4"),
 ("tri-rapide","4ème (Bac)","Le tri rapide","Un pivot, deux parties, la récursivité.","Capsule_Tri_Rapide_Bac.mp4"),
 ("tri-fusion","4ème (Bac)","Le tri par fusion","Couper, trier chaque moitié, fusionner.","Capsule_Tri_Fusion_Bac.mp4"),
 ("crible","4ème (Bac)","Le crible d'Ératosthène","Rayer les multiples pour trouver les nombres premiers.","Capsule_Crible_Bac.mp4"),
 ("glouton-monnaie","4ème (Bac)","La stratégie gloutonne : rendu de monnaie","Le meilleur choix local à chaque étape.","Capsule_Glouton_Monnaie_Bac.mp4"),
 ("recursivite-factorielle","4ème (Bac)","La récursivité : la factorielle","Cas de base, appel plus petit, descente et remontée.","Capsule_Recursivite_Factorielle_Bac.mp4"),
 ("fibonacci","4ème (Bac)","La suite de Fibonacci","Version itérative et version récursive.","Capsule_Fibonacci_Bac.mp4"),
 ("pascal","4ème (Bac)","Le triangle de Pascal","Construire les coefficients binomiaux dans une matrice.","Capsule_Pascal_Bac.mp4"),
 ("arrangements-combinaisons","4ème (Bac)","Arrangements et combinaisons","Calculer Aₙᵖ et Cₙᵖ, avec la relation récursive.","Capsule_Arrangements_Combinaisons_Bac.mp4"),
 ("suite-recurrente","4ème (Bac)","La suite récurrente d'ordre 1","Une seule variable, mise à jour à chaque tour.","Capsule_Suite_Recurrente_Bac.mp4"),
 ("nombre-or","4ème (Bac)","Le nombre d'or","Le quotient de deux termes de Fibonacci.","Capsule_Nombre_Or_Bac.mp4"),
 ("thue-morse","4ème (Bac)","La suite de Thue-Morse","Une chaîne qui s'allonge avec son complément.","Capsule_Thue_Morse_Bac.mp4"),
 ("point-fixe","4ème (Bac)","Le point fixe d'une fonction","Chercher x tel que f(x) = x.","Capsule_Point_Fixe_Bac.mp4"),
 ("pi-euler","4ème (Bac)","π par la formule d'Euler","Une somme d'inverses de carrés.","Capsule_Pi_Euler_Bac.mp4"),
 ("pi-wallis","4ème (Bac)","π par la formule de Wallis","Un produit de fractions.","Capsule_Pi_Wallis_Bac.mp4"),
 ("fichier-texte","4ème (Bac)","Le fichier texte","Écrire puis lire ligne par ligne.","Capsule_Fichier_Texte_Bac.mp4"),
 ("fichier-type","4ème (Bac)","Le fichier typé","Des enregistrements entiers dans un fichier.","Capsule_Fichier_Type_Bac.mp4"),
 ("sac-a-dos","4ème (Bac)","Le sac à dos","Objets fractionnables : une stratégie gloutonne.","Capsule_Sac_A_Dos_Bac.mp4"),
 ("syracuse","4ème (Bac)","La suite de Syracuse","Pair : on divise par 2, impair : 3n + 1.","Capsule_Syracuse_Bac.mp4"),
 ("tri-shell","4ème (Bac)","Le tri Shell","Un tri par insertion avec des écarts.","Capsule_Tri_Shell_Bac.mp4"),
 ("conway","4ème (Bac)","La suite de Conway","Lire et dire : chaque terme décrit le précédent.","Capsule_Conway_Bac.mp4"),
 ("horner","4ème (Bac)","De la base b à la base 10","Le schéma de Horner : n ← n × b + valeur du chiffre.","Capsule_Horner_Bac.mp4"),
 ("tribonacci","4ème (Bac)","La suite de Tribonacci","Chaque terme est la somme des trois précédents.","Capsule_Tribonacci_Bac.mp4"),
 ("mediane","4ème (Bac)","La médiane d'un tableau","On trie une copie, puis on lit la valeur centrale.","Capsule_Mediane_Bac.mp4"),
 ("newton","4ème (Bac)","La racine cubique par Newton","Une approximation corrigée jusqu'à la précision voulue.","Capsule_Newton_Bac.mp4"),
 ("hanoi","4ème (Bac)","Les tours de Hanoï","Deux appels récursifs autour d'un déplacement.","Capsule_Hanoi_Bac.mp4"),
 ("nombres-amiables","4ème (Bac)","Les nombres amiables","Deux nombres qui s'échangent leurs diviseurs.","Capsule_Amiables_Bac.mp4"),
 ("chiffres-romains","4ème (Bac)","Les chiffres romains","Deux tableaux parallèles, du plus grand au plus petit.","Capsule_Romains_Bac.mp4"),
 ("multiplication-russe","4ème (Bac)","La multiplication russe","On divise A par 2, on double B.","Capsule_Russe_Bac.mp4"),
 ("pgcd","4ème (Bac)","Le PGCD d'Euclide","(a, b) devient (b, a Mod b) jusqu'à b = 0.","Capsule_PGCD_Bac.mp4"),
 ("nombre-premier","4ème (Bac)","Le nombre premier","On teste les diviseurs d = 2, 3, 4…","Capsule_Premier_Bac.mp4"),
 ("puissance-rapide","4ème (Bac)","La puissance rapide","n pair : on élève au carré ; n impair : a × aⁿ⁻¹.","Capsule_Puissance_Rapide_Bac.mp4"),
 ("palindrome","4ème (Bac)","Le palindrome récursif","On compare les extrémités, puis on recommence.","Capsule_Palindrome_Bac.mp4"),
 ("facteurs-premiers","4ème (Bac)","Les facteurs premiers","Décomposer un entier en produit de facteurs premiers : 60 = 2 x 2 x 3 x 5.","Capsule_Facteurs_Premiers_Bac.mp4"),
 ("anagrammes","4ème (Bac)","Les anagrammes","Deux mots avec les mêmes lettres : POS, EFFACER et récursivité.","Capsule_Anagrammes_Bac.mp4"),
 ("serie-harmonique","4ème (Bac)","La série harmonique","Répéter … Jusqu'à : additionner 1/n jusqu'à dépasser k.","Capsule_Harmonique_Bac.mp4"),
 ("tri-fichier-texte","4ème (Bac)","Trier les lignes d'un fichier texte","Lire les lignes dans un tableau, trier, réécrire le fichier.","Capsule_Tri_Fichier_Bac.mp4"),
 ("suite-de-lucas","4ème (Bac)","La suite de Lucas","Comme Fibonacci, mais en partant de 2 et 1 : 2, 1, 3, 4, 7, 11…","Capsule_Lucas_Bac.mp4"),
 ("suite-de-padovan","4ème (Bac)","La suite de Padovan","P(n) = P(n−2) + P(n−3) avec trois variables qu'on décale.","Capsule_Padovan_Bac.mp4"),
 ("minimum-deux-moities","4ème (Bac)","Le minimum en deux moitiés","Diviser pour régner : couper le tableau en deux et garder le plus petit.","Capsule_Minimum_Bac.mp4"),
 ("sophie-germain","4ème (Bac)","Premiers de Sophie Germain","p et 2p + 1 sont premiers : deux tests reliés par Et.","Capsule_Sophie_Germain_Bac.mp4"),
 ("premiers-circulaires","4ème (Bac)","Les premiers circulaires","197 → 971 → 719 : toutes les rotations des chiffres sont premières.","Capsule_Circulaires_Bac.mp4"),
 ("compter-un-chiffre","4ème (Bac)","Compter un chiffre","Récursivité : combien de fois 3 dans 30303 ? Descente puis remontée.","Capsule_Compte_Chiffre_Bac.mp4"),
 ("inverser-tableau","4ème (Bac)","Inverser un tableau","Échanger les extrêmes puis recommencer vers le centre, sur place.","Capsule_Inverser_Bac.mp4"),
 ("triangle-etoiles","4ème (Bac)","Triangle d'étoiles récursif","L'appel récursif avant l'affichage : les lignes courtes d'abord.","Capsule_Triangle_Bac.mp4"),
 ("capital-livret","4ème (Bac)","Le capital d'un livret","Récursif ou itératif : 1000 à 10 % pendant 3 ans donne 1331.","Capsule_Capital_Bac.mp4"),
 ("square-free","4ème (Bac)","Les nombres square-free","Aucun carré parfait > 1 ne divise n : on teste d × d.","Capsule_SquareFree_Bac.mp4"),
 ("boite-volume-maximal","4ème (Bac)","La boîte de volume maximal","Balayer x tant que le volume augmente : Répéter … Jusqu'à V < Vp.","Capsule_Boite_Bac.mp4"),
 ("aire-sous-courbe","4ème (Bac)","L'aire sous la courbe","Rectangles ou trapèzes pour f(x) = x² : les trapèzes convergent plus vite.","Capsule_Aire_Bac.mp4"),
 ("somme-des-chiffres","4ème (Bac)","La somme des chiffres","Récursivité : dernier chiffre + somme des chiffres du reste. Descente puis remontée.","Capsule_Somme_Chiffres_Bac.mp4"),
 ("maximum-tableau","4ème (Bac)","Le maximum d'un tableau","Récursivité : comparer le dernier élément au maximum des précédents.","Capsule_Maximum_Tableau_Bac.mp4"),
 ("chemins-grille","4ème (Bac)","Les chemins dans une grille","Récursivité : la somme des chemins du haut et de la gauche.","Capsule_Chemins_Bac.mp4"),
 ("conversion-recursive","4ème (Bac)","Conversion récursive en base b","ConvB : convertir le reste, puis ajouter le dernier chiffre.","Capsule_ConvB_Bac.mp4"),
 ("fusion-tableaux","4ème (Bac)","Fusion de deux tableaux triés","Trois indices i, j, k : on copie le plus petit, puis on recopie les restes.","Capsule_Fusion_Tableaux_Bac.mp4"),
 ("binaire-hexadecimal","4ème (Bac)","Du binaire à l'hexadécimal","Groupes de 4 bits : 1011110 donne 5E.","Capsule_Bin_Hexa_Bac.mp4"),
 ("monnaie-stock-limite","4ème (Bac)","Rendre la monnaie avec un stock","Glouton avec un nombre limité de pièces : nb ≤ S[i].","Capsule_Monnaie_Stock_Bac.mp4"),
 ("chiffrement-decalage","4ème (Bac)","Le chiffrement par décalage","Chaque lettre décalée de k positions, modulo 26.","Capsule_Cesar_Bac.mp4"),
 ("tri-comptage","4ème (Bac)","Le tri par comptage","Compter chaque note, puis réécrire dans l'ordre, sans comparer.","Capsule_Tri_Comptage_Bac.mp4"),
 ("ligne-pascal","4ème (Bac)","Une ligne du triangle de Pascal","Un seul tableau mis à jour de droite à gauche.","Capsule_Ligne_Pascal_Bac.mp4"),
 ("pi-quart-cercle","4ème (Bac)","π par le quart de cercle","Aire du quart de cercle par rectangles, puis multiplier par 4.","Capsule_Pi_Cercle_Bac.mp4"),
 ("limite-suite","4ème (Bac)","La limite d'une suite","On s'arrête quand deux termes consécutifs sont très proches.","Capsule_Limite_Suite_Bac.mp4"),
 ("matrice-symetrique","4ème (Bac)","La matrice symétrique","Comparer M[l, c] et M[c, l] au-dessus de la diagonale.","Capsule_Matrice_Symetrique_Bac.mp4"),
 ("nombre-de-chiffres","4ème (Bac)","Le nombre de chiffres récursif","Compter les chiffres avec n Div 10.","Capsule_Nombre_Chiffres_Bac.mp4"),
 ("somme-alternee","4ème (Bac)","La somme alternée","0 − 1 + 2 − 3 + … ± N avec un test de parité.","Capsule_Somme_Alternee_Bac.mp4"),
 ("palindrome-binaire","4ème (Bac)","Le palindrome binaire","Renverser l'écriture binaire avec Mod 2 et Div 2.","Capsule_Palindrome_Binaire_Bac.mp4"),
 ("nombre-occurrences","4ème (Bac)","Le nombre d'occurrences","Compter combien de fois X apparaît dans T.","Capsule_Nombre_Occurrences_Bac.mp4"),
 ("diagonales-matrice","4ème (Bac)","Les diagonales d'une matrice","M[i, i] et M[i, n − 1 − i] avec une seule boucle.","Capsule_Diagonales_Matrice_Bac.mp4"),
 ("somme-pairs-recursive","4ème (Bac)","La somme des éléments pairs récursive","Traiter la dernière case puis le reste du tableau.","Capsule_Somme_Pairs_Recursive_Bac.mp4"),
 ("fraction-irreductible","4ème (Bac)","La fraction irréductible","Diviser numérateur et dénominateur par le PGCD.","Capsule_Fraction_Irreductible_Bac.mp4")]
cc = "".join(f'<article class="notion" id="{i}"><div class="notion-tete"><h3>{esc(t)}</h3></div><div class="notion-corps"><p><b>{n} année.</b> {esc(d)}</p><video controls preload="metadata" playsinline style="width:100%;max-width:760px;border-radius:10px;background:#fff;border:1px solid #d5e0ee"><source src="assets/capsules/{f}" type="video/mp4"></video></div></article>' for i, n, t, d, f in CAPS)
page("capsules.html", "Capsules vidéo", bandeau("Capsules vidéo", "Une notion, une capsule", "Les QR codes des livres d'algorithmique ouvrent directement la capsule de la notion.", [f"{len(CAPS)} capsules", "Voix off · Zouaghi Mohamed"]) + f'<div class="page pleine"><p id="toutes" style="display:none;margin:0 0 14px"><a class="btn" href="capsules.html" style="display:inline-block;padding:9px 16px;border-radius:10px;background:#1f5fa8;color:#fff;text-decoration:none;font-weight:700">▶ Voir toutes les capsules</a></p><section class="module">{cc}</section></div>'
    + """<script>(function(){function f(){var h=decodeURIComponent(location.hash.slice(1)),a=document.querySelectorAll('.notion'),ok=false;if(h){a.forEach(function(e){if(e.id===h)ok=true;});}
a.forEach(function(e){e.style.display=(ok&&e.id!==h)?'none':'';});document.getElementById('toutes').style.display=ok?'block':'none';
if(ok){var v=document.querySelector('#'+h+' video');if(v)v.scrollIntoView({block:'center'});}}
window.addEventListener('hashchange',f);f();})();</script>""")

# Accueil
cartes = "".join(f'<a class="niveau-carte" href="niveau-{n}.html" style="--c:var(--n{n})"><div class="haut"><b>{n}</b><div><h3>{TITRES[n][0]}</h3><p>{TITRES[n][1]}</p></div></div><ul><li>{TITRES[n][2]}</li></ul></a>' for n in (2, 3, 4))
regles = ["Fins de structure : FinSi, Fin Pour, Fin Tant que, Fin Selon.", "Écrire et Écrire_nl pour l'affichage ; indices des tableaux à partir de 0 ; objets décrits dans « Déclaration des objets ».", "Matrices : M [i, j] en algorithme, M[i][j] en Python.", "Procédure : paramètre @ en algorithme, global en Python, aucun return.", "Fonction : un seul Retourner, un seul résultat simple.", "Python : numpy.array, import pickle as pic, isdecimal, dict(…) pour les enregistrements ; ni append, ni +=, ni break."]
page("index.html", "Accueil", bandeau("Guide de l'enseignant", "Enseigner l'algorithmique avec la bonne convention", "Pour chaque notion, la syntaxe algorithmique et son implémentation Python, de la 2ème année au Bac.", [f"{len(D)} éléments", "Algorithme ↔ Python"]) +
 f'<div class="page pleine"><h2 class="titre-section">Choisir un niveau</h2><div class="niveaux">{cartes}</div><h2 class="titre-section">Les règles qui reviennent à tous les niveaux</h2><div class="retenir"><ul class="coches">{"".join("<li>%s</li>" % esc(r) for r in regles)}</ul></div>'
 '<div class="enc att" style="margin-top:24px"><b class="ico">!</b><span>Ordre de priorité des sources : <b>Bac</b> : convention 2024, puis 2021. <b>3ème et 2ème</b> : aide pédagogique 2026, puis convention 2024, puis convention 2021. La convention 2021 fournit la colonne Python et les points que la 2024 ne définit pas. Quand deux sources diffèrent, la première cité s\'applique.</span></div></div>')
print("ok", len(D))
