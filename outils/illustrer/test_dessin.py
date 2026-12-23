"""Vérifications géométriques des personnages et des décors partagés."""
import math
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import base
import fantastique


def centre(x, y, *args):
    """Repérer le centre de la main à travers les transformations du SVG."""
    return base.occuper(x, y, x, y)


class TestDessin(unittest.TestCase):
    def verifier_mains(self, dessin, points, miroir):
        zones = base.zones_reperes(dessin)[:2]
        self.assertEqual(len(zones), 2)
        if miroir:
            zones.reverse()
        for (x, y, _, _), (px, py) in zip(zones, points):
            self.assertAlmostEqual(x, px, delta=0.1)
            self.assertAlmostEqual(y, py, delta=0.1)

    @patch.object(fantastique, "_main", centre)
    def test_mains_personne(self):
        for robe in (True, False):
            for bras in ("tend", "dos", "course", "donne"):
                for flip in (True, False):
                    options = dict(bras=bras, robe=robe, stature="ancien", flip=flip, carrure="fine")
                    dessin = fantastique.personne(378, 724, 1.35, **options)
                    points = fantastique.mains_personne(378, 724, 1.35, **options)
                    self.verifier_mains(dessin, points, flip)

    @patch.object(base, "_main", centre)
    def test_pattes(self):
        for bras in ("court", "salut", "dos", "montre"):
            dessin = base.perso("ours", 320, 700, 1.2, bras=bras, flip=True)
            self.verifier_mains(dessin, base.mains(320, 700, 1.2, bras, True), True)

    def test_doigt_tendu(self):
        # Le doigt prolonge la main, même en miroir. Sa zone ne descend
        # pas jusqu'au sol, où la coccinelle doit pouvoir se poser.
        for miroir in (True, False):
            dessin = fantastique.personne(400, 700, bras="designe", flip=miroir)
            x, y = fantastique.mains_personne(400, 700, bras="designe", flip=miroir)[0 if miroir else 1]
            gauche, haut, droite, bas = base.zones_reperes(dessin)[0]
            self.assertGreater(x - gauche if miroir else droite - x, 20)
            self.assertLess(haut, y)
            self.assertLess(bas, y + 20)

    def test_main_qui_tient(self):
        # La même pose sert à montrer du doigt ou à présenter un objet.
        with patch.object(fantastique, "_main", wraps=base._main) as main:
            fantastique.personne(bras="montre")
            self.assertEqual(main.call_args.args[-1], "montre")
            fantastique.personne(bras="montre", objet=base.cercle(86, -130, 18, "#fcc419"))
            self.assertIsNone(main.call_args.args[-1])

    def test_couronne_grenouille(self):
        dessin = base.perso("grenouille", acc=("couronne",))
        # Les deux globes sont peints par-dessus la base de la couronne.
        elements = list(ElementTree.fromstring(dessin).iter())
        pointe = next(i for i, e in enumerate(elements) if "-240" in e.get("points", ""))
        globes = [i for i, e in enumerate(elements) if e.tag == "circle" and e.get("r") == "23"]
        self.assertEqual(len(globes), 2)
        self.assertLess(pointe, min(globes))

    def test_fleur_sans_tige(self):
        # Une fleur dans les cheveux garde ses pétales, sans feuilles ni tige.
        fleur = ElementTree.fromstring(base.fleur(0, 0, tige=0))
        plante = ElementTree.fromstring(base.fleur(0, 0))
        self.assertEqual(len(fleur.findall("circle")), len(plante.findall("circle")))
        self.assertFalse(fleur.findall("path"))
        self.assertTrue(plante.findall("path"))
        self.assertEqual(len(plante.findall("g")), 2)

    def test_pupille(self):
        for style in ("normal", "grand", "bas"):
            for taille in (0.4, 0.84, 1.5):
                svg = base.oeil(0, 0, style, (1, 1), True, taille)
                blanc, bord, iris, pupille, *reflets = ElementTree.fromstring(base.g(svg))
                self.assertEqual(len(reflets), 2)
                for forme in (bord, iris, pupille, *reflets):
                    distance = math.hypot(float(forme.get("cx")), float(forme.get("cy")))
                    rayon = float(forme.get("r") or forme.get("rx"))
                    self.assertLessEqual(distance + rayon, float(blanc.get("r")) + 0.15)
                for reflet in reflets:
                    dx, dy = (float(reflet.get(a)) - float(bord.get(a)) for a in ("cx", "cy"))
                    self.assertLessEqual(math.hypot(dx, dy) + float(reflet.get("r")),
                                         float(bord.get("rx")) + 0.15)

    def test_eau(self):
        S = base.Scene(1200, 540)
        base.eau(S, 80, vagues=False)
        self.assertNotIn("<path", "".join(S.els))

        def rides():
            scene = base.Scene(1200, 540)
            base.eau(scene, 80)
            return [ligne for ligne in scene.els if ligne.startswith("<path")]

        dessin = rides()
        self.assertEqual(dessin, rides())
        points = [(float(x), float(y)) for x, y in re.findall(r"M ([0-9.]+) ([0-9.]+)", "".join(dessin))]
        # Les rides atteignent le bord droit et le bas, même sur un plan large.
        self.assertGreater(max(x for x, y in points), 1100)
        self.assertGreater(max(y for x, y in points), 490)


if __name__ == "__main__":
    unittest.main()
