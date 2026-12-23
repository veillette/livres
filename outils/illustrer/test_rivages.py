"""Contrôler les compositions absentes du catalogue avec python3 outils/illustrer/test_rivages.py."""
import unittest
from xml.etree import ElementTree

from base import BETE_CACHEE, Scene, perso, zones_reperes
from fantastique import personne
from rivages import baie, libellule, marais, vallee


class TestRivages(unittest.TestCase):
    def test_gestes(self):
        for geste in ("ecoute", "appelle", "scrute", "berce", "cueille", "patine"):
            for nom in ("loutre", "raton", "panda_roux", "adulte"):
                with self.subTest(geste=geste, nom=nom):
                    S = Scene()
                    if nom == "adulte":
                        dessin = personne(400, 710, stature=nom, bras=geste, flip=True)
                    else:
                        dessin = perso(nom, 400, 710, bras=geste, flip=True, regard=(1, 0))
                    x0, y0, x1, y1 = zones_reperes(dessin)[0]
                    self.assertTrue(x0 < 400 < x1 and y0 < 560 < 710 <= y1)
                    S.add(dessin)
                    ElementTree.fromstring(S.svg())

    def test_berges(self):
        self.addCleanup(BETE_CACHEE.__setitem__, 0, BETE_CACHEE[0])
        BETE_CACHEE[0] = "coccinelle"
        for decor, options in ((baie, {}), (baie, dict(soir=True, bateau=False)),
                               (vallee, {}), (marais, {})):
            with self.subTest(decor=decor.__name__, options=options):
                S = Scene()
                decor(S, **options)
                S.add(perso("raton", 400, 720, 1.4, bras="scrute"))
                self.assertIsNotNone(S.place_bete("rive.svg"))
                if options.get("soir"):
                    self.assertEqual(S.moment, "nuit")
                    self.assertGreaterEqual(len(S.lumieres_auto), 2)
                ElementTree.fromstring(S.svg("rive.svg"))

    def test_libellule(self):
        self.assertTrue(zones_reperes(libellule(350, 400, rot=25, flip=True)))


if __name__ == "__main__":
    unittest.main()
