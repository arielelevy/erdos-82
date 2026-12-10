"""Pruebas de unidad de las funciones auxiliares de gate_g.py (QA final, ola 4).

Sólo entradas de juguete (3 a 5 vértices o vectores de 2 bits): no corren los
bloques A, B ni C del gate, que son el cómputo del objetivo y van a erdos3.
Cada valor esperado sale de la definición (graph6 de McKay, circulante ±s,
rango sobre F₂, pareja complementaria), no de lo que devuelve el script hoy.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate_g  # noqa: E402


class Graph6(unittest.TestCase):
    def test_camino_respeta_el_orden_de_bits(self):
        # "Bg": n = 3; 'g' = 40 = 101000 → pares (0,1), (0,2), (1,2) = 1, 0, 1.
        n, adj = gate_g.graph6("Bg")
        self.assertEqual(n, 3)
        self.assertEqual(adj, [0b010, 0b101, 0b010])


class Circulante(unittest.TestCase):
    def test_c5_usa_mas_y_menos_el_salto(self):
        adj = gate_g.circulante(5, (1,))
        self.assertEqual(adj[0], (1 << 1) | (1 << 4))
        self.assertEqual(sorted({a.bit_count() for a in adj}), [2])


class FRegular(unittest.TestCase):
    def test_camino_y_triangulo(self):
        _, camino = gate_g.graph6("Bg")
        self.assertEqual(gate_g.F(camino, range(3)), 2)
        _, triangulo = gate_g.graph6("Bw")
        self.assertEqual(gate_g.F(triangulo, range(3)), 3)


class RangoF2(unittest.TestCase):
    def test_dependiente(self):
        self.assertEqual(gate_g.rango_f2([0b01, 0b10, 0b11]), 2)


class ParejasComplementarias(unittest.TestCase):
    def obtenidos(self, W, D):
        vistos = {}
        original = gate_g.chequear
        gate_g.chequear = lambda nombre, obtenido, esperado: vistos.__setitem__(nombre, obtenido)
        try:
            gate_g.analiza_familia("t", W, D)
        finally:
            gate_g.chequear = original
        return vistos["C t: parejas con suma 1 (Z_2)"]

    def test_cuenta_la_pareja_complementaria(self):
        self.assertEqual(self.obtenidos([0b00, 0b11], 2), 1)

    def test_no_cuenta_disjuntas_no_complementarias(self):
        self.assertEqual(self.obtenidos([0b00, 0b01], 2), 0)


if __name__ == "__main__":
    unittest.main()
