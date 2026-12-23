"""Paysages de 800 × 800. Le sol commence vers y = 625, les pieds vont vers 720."""
from animaux import roseau
from base import (arbre, bosquet, chemin, ciel, cercle, collines, cylindre, eau,
                  ellipse, lumiere_auto, lune, nuage, nuit, occuper, pic, place,
                  poly, rect, sapin, sol, soleil, trait, volume)


def phare(x, y, s=1, couleur="#d95542", allume=False):
    """Pied de la tour en (x, y), en coordonnées de scène pour le halo."""
    m = [chemin("M -45 0 L -27 -188 H 27 L 45 0 Z", cylindre("#fff6dd")),
         chemin("M -39 -60 L -34 -110 H 34 L 39 -60 Z", cylindre(couleur)),
         rect(-11, -36, 22, 36, "#344561", rx=9), cercle(5, -15, 2, "#ffd564")]
    for h in (-86, -144):
        m.append(cercle(0, h, 9, "#385169", stroke="#ffecba", stroke_width=3))
        m.append(trait(-3, h, 1, h-4, "#c1e9ed", 2))
    m.append(rect(-24, -232, 48, 44, "#ffed94" if allume else "#93cddd", rx=3))
    for dx in (-24, -9, 9, 24):
        m.append(trait(dx, -232, dx, -187, "#33445a", 4))
    m.extend([rect(-38, -190, 76, 10, "#344561", rx=4),
              chemin("M -34 -230 Q 0 -273 34 -230 Z", cylindre(couleur)),
              trait(0, -249, 0, -263, "#344561", 4),
              cercle(0, -264, 5, "#edaf48")])
    if allume:
        lumiere_auto(x, y - 211*s, 115*s, "#ffda71", 0.85)
    return place(m, x, y, s)


def voilier(x, y, s=1, couleur="#e76b50", flip=False):
    """Flottaison en (x, y), avec sillage et reflet."""
    m = [ellipse(0, 5, 80, 7, "#fff9da", opacity=0.55),
         trait(-7, -12, -7, -127, "#604656", 4),
         poly([(-7, -127), (-39, -119), (-7, -111)], couleur),
         chemin("M -13 -106 Q -57 -62 -64 -28 L -13 -28 Z", "#fff8db"),
         chemin("M 0 -109 Q 53 -62 58 -28 H 0 Z", couleur),
         chemin("M 0 -67 H 36 L 45 -53 H 0 Z", "#fff8db"),
         chemin("M -72 -22 H 74 L 48 0 H -51 Z", "#384e69"),
         trait(-60, -16, 60, -16, "#f5c367", 4)]
    for i in range(4):
        m.append(ellipse(12 + (-1)**i * 7, 12+i*8, 41-i*8, 2, couleur, opacity=0.48))
    return place(m, x, y, s, flip=flip)


def libellule(x, y, s=1, couleur="#188f95", rot=0, flip=False):
    """Libellule de profil, ailes translucides nervurées."""
    m = []
    for angle in (-19, 16):
        aile = [ellipse(-9, -26, 12, 34, "#e7ffff", rot=-24, opacity=0.8,
                        stroke="#619ba6", stroke_width=2),
                chemin("M 3 0 L -18 -48 M -9 -28 L -5 -42 M -12 -35 L -26 -39",
                       stroke="#619ba6", sw=1.4)]
        m.append(place(aile, rot=angle))
    for i in range(8):
        m.append(ellipse(-9*i, i*i*0.19, 6, 5-i*0.32, couleur if i%2 else "#235875"))
    m.extend([ellipse(7, 0, 16, 9, volume(couleur)), cercle(23, -3, 11, couleur),
              cercle(26, -6, 7, "#233957"), cercle(28, -9, 2.5, "#ffffff"),
              occuper(-70, -66, 36, 18)])
    return place(m, x, y, s, rot=rot, flip=flip)


def cascade(x, y, s=1):
    """Chute entre deux parois de roche, écume au pied en (x, y)."""
    m = []
    for cote in (-1, 1):
        m.append(place([chemin("M 0 0 L 0 -194 L 94 -210 L 127 -170 L 158 -86 L 210 0 Z", "#66738b"),
                        chemin("M 44 -190 L 103 -165 L 68 -65 L 97 0 H 0 Z", "#43556d"),
                        chemin("M 109 -148 L 91 -79 L 157 -41 M 62 -112 L 78 -149",
                               stroke="#99a4af", sw=6),
                        chemin("M 0 -185 Q 51 -236 102 -212 L 135 -169 Q 74 -198 0 -172 Z", "#539471")],
                       flip=cote < 0))
    m.append(chemin("M -36 -183 Q -40 -75 -73 0 H 72 Q 43 -67 36 -183 Z", "#93d9e7"))
    for dx in (-30, -21, -5, 13, 24, 32):
        m.append(chemin(f"M {dx} -179 Q {dx} -98 {dx*1.8} {-14-abs(dx)}",
                        stroke="#e5fcff", sw=5 if dx%2 else 9))
    m.append(ellipse(0, 6, 118, 12, "#daffff", opacity=0.65))
    for i, r in enumerate((13, 22, 17, 32, 22, 26, 11)):
        m.append(ellipse(27*(i-3), -5, r+6, r, "#efffff"))
        m.append(cercle(27*(i-3)+7, -r-16, 3+i%3, "#efffff"))
    return place(m, x, y, s)


def baie(S, soir=False, bateau=True):
    """Baie de sable fin, phare sur le promontoire à gauche."""
    if soir:
        nuit(S, "#302f63", "#ed987d")
        S.add(lune(609, 140, 58))
    else:
        ciel(S, "#6cbde0", "#ffebba")
        S.add(soleil(609, 140, 58), nuage(486, 185, 0.8), nuage(185, 89, 0.5))
    eau(S, 387, "#405b87" if soir else "#349fae", "#91c6da")
    for i in range(12):
        S.add(ellipse(609 + (-1)**i*12, 400+i*17, 20+i*4, 3, "#ffefaa", opacity=0.53))
    S.add(chemin("M 0 322 L 194 317 L 270 363 L 323 426 H 0 Z", "#635a69"),
          chemin("M 0 322 L 194 317 L 140 426 H 0 Z", "#968687"),
          chemin("M 0 286 Q 161 256 269 362 Q 124 314 0 347 Z", "#58886b"),
          phare(132, 312, 0.92, allume=soir))
    if bateau:
        S.add(voilier(680, 507, 0.78))
    S.add(chemin("M 0 601 Q 153 553 390 600 T 800 599 V 669 H 0 Z", "#def6ec"))
    sol(S, 619, "#f4d299", bosse=38)


def vallee(S, chute=True):
    """Lac de montagne, chute d'eau et sapins étagés sur les deux rives."""
    ciel(S, "#84b9db", "#fff1c9")
    S.add(nuage(394, 140, 0.8), pic(-169, 482, 187, 87, 574, 482, "#94a1be"),
          pic(195, 482, 585, 41, 982, 482, "#7e8eae"))
    collines(S, 478, "#76ab99", hauteur=112, bosquets=False)
    eau(S, 474, "#429aab", "#a1deda")
    if chute:
        S.add(cascade(320, 489, 0.93))
    for x, k in ((19, 1.1), (99, 0.71), (654, 0.8), (715, 1.13), (798, 1.6)):
        S.add(sapin(x, 636, k, "#215e55", "#338070"))
    sol(S, 618, "#99c773")


def marais(S, graine=4, insectes=True):
    """Marais d'automne, îlots de roseaux et rideau d'arbres cuivrés."""
    ciel(S, "#ef997e", "#ffeaca")
    S.add(soleil(303, 228, 69, "#ffe19a", rayons=False))
    collines(S, 428, "#bd927f", graine=graine, hauteur=82, bosquets=False)
    for i, taille in enumerate((2.4, 2.8, 1.9, 1.4, 1.7, 2.6, 1.6, 2.2, 3.2)):
        S.add(bosquet(i*103, 421, taille, ("#ab5944", "#df973e", "#99614d")[i%3],
                     graine+i, nb=5))
    S.add(chemin("M 0 407 Q 154 385 338 417 Q 543 420 800 389 V 426 H 0 Z", "#958542"))
    eau(S, 420, "#699e98", "#d9dbac")
    for i in range(7):
        S.add(ellipse(303 + (-1)**i*9, 432+i*16, 53-i*5, 3, "#ffe096", opacity=0.62))
    for x, y, k in ((90, 480, 0.55), (555, 468, 0.42), (710, 581, 0.9)):
        S.add(ellipse(x, y, 88*k, 8*k, "#f5d58b"))
        for i in range(-2, 3):
            S.add(roseau(x+19*i*k, y, k, h=186-28*abs(i), couleur="#796936", rot=i*8))
    sol(S, 628, "#c4b45e")
    S.add(arbre(35, 674, 1.65, "#e39832", "#bc5837"))
    if insectes:
        S.add(libellule(502, 300, 0.65, rot=-12), libellule(624, 335, 0.46, flip=True))
