"""Focal tests for Q0 instruments. Run on erdos3, never locally."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from ortools.sat.python import cp_model
import census

ROOT = Path(__file__).parent
GENG = sys.argv.pop(1)


def decode_graph6(text):
    n = ord(text[0])-63
    bits = "".join(f"{ord(c)-63:06b}" for c in text[1:])
    rows = [0]*n
    position = 0
    for v in range(n):
        for u in range(v):
            if bits[position] == "1":
                rows[u] |= 1 << v
                rows[v] |= 1 << u
            position += 1
    return rows


def brute(rows):
    n = len(rows)
    answer = [0]*n
    for k in range(1, n):
        for subset in itertools.combinations(range(n), k):
            degrees = [sum((rows[u] >> v) & 1 for v in subset) for u in subset]
            if len(set(degrees)) == 1:
                for v in set(range(n))-set(subset):
                    answer[v] = max(answer[v], k)
    return answer


class Instruments(unittest.TestCase):
    def test_cp_against_all_unlabelled_graphs_through_five(self):
        count = 0
        for n in range(2, 6):
            generated = subprocess.run([GENG, "-q", str(n)], capture_output=True, text=True, check=True)
            for graph6 in generated.stdout.splitlines():
                rows = decode_graph6(graph6)
                wanted = brute(rows)
                actual = census.exact_cp(rows, 10)
                self.assertTrue(actual["exact"], graph6)
                self.assertEqual(actual["value"], wanted[0], graph6)
                census.verify_witness(rows, actual["witness"])
                if actual["value"] < n-1:
                    self.assertTrue(any(r["threshold"] == actual["value"]+1 and r["status"] == "UNSAT"
                                        for r in actual["trace"]), graph6)
                degrees = {row.bit_count() for row in rows}
                if len(degrees) == 1:
                    out = subprocess.run([str(ROOT / "q0_enum"), str(n), str(next(iter(degrees)))],
                                         input=graph6+"\n", capture_output=True, text=True, check=True)
                    self.assertEqual(json.loads(out.stdout)["minimum"], min(wanted), graph6)
                count += 1
        self.assertEqual(count, 51)
        print(json.dumps({"cp_vs_independent_enumeration_graphs": count}), flush=True)

    def test_threshold_does_not_assume_exact_sizes_are_monotone(self):
        rows = [sum(1 << v for v in range(8) if v != u and v//4 == u//4) for u in range(8)]
        result = census.decide(rows, 5, 10)
        self.assertEqual(result["status"], "SAT")
        self.assertGreaterEqual(len(result["witness"]), 6)
        self.assertEqual(census.exact_cp(rows, 10)["value"], 6)
        self.assertEqual(census.exact_cp(census.circulant(5, 1), 10)["value"], 2)

    def test_unknown_and_invalid_are_not_unsat(self):
        self.assertEqual(census.outcome(cp_model.UNKNOWN), "UNKNOWN")
        self.assertEqual(census.outcome(cp_model.INFEASIBLE), "UNSAT")
        with self.assertRaises(RuntimeError):
            census.outcome(cp_model.MODEL_INVALID)
        with patch.object(census, "decide", return_value={"threshold": 3, "status": "UNKNOWN"}):
            result = census.exact_cp(census.circulant(5, 1), 10)
        self.assertFalse(result["exact"])
        self.assertNotIn("value", result)

    def test_circulant_coverage_and_paley_control(self):
        for p in census.PRIMES:
            reps = list(census.representatives(p))
            self.assertEqual(sum(r["connection_sets"] for r in reps), 1 << max(1, (p-1)//2))
            for item in reps:
                rows = census.circulant(p, item["mask"])
                self.assertEqual(len({r.bit_count() for r in rows}), 1)
                self.assertTrue(all(not (row >> u) & 1 for u, row in enumerate(rows)))
                self.assertTrue(all(((rows[u] >> v) & 1) == ((rows[v] >> u) & 1)
                                    for u in range(p) for v in range(p)))
        for p in (5, 13, 17, 29):
            residues = {x*x % p for x in range(1, p)}
            rows = [sum(1 << v for v in range(p) if (v-u) % p in residues) for u in range(p)]
            self.assertEqual(len(residues), (p-1)//2)
            census.verify_witness(rows, sorted(residues))
        print('{"paley_neighborhood_controls":[5,13,17,29]}', flush=True)

    def test_double_copy_gadget_failure(self):
        count = 0
        for n in range(2, 6):
            for code in range(1 << (n*(n-1)//2)):
                rows = [0]*n
                for b, (u, v) in enumerate(itertools.combinations(range(n), 2)):
                    if (code >> b) & 1:
                        rows[u] |= 1 << v
                        rows[v] |= 1 << u
                lifted = []
                for layer in range(2):
                    for u in range(n):
                        row = 0
                        for other in range(2):
                            for v in range(n):
                                edge = (rows[u] >> v) & 1
                                if (layer == other and edge) or (layer != other and u != v and not edge):
                                    row |= 1 << (other*n+v)
                        lifted.append(row)
                self.assertEqual({r.bit_count() for r in lifted}, {n-1})
                for deleted in range(n):
                    subset = [u for u in range(2*n) if u % n != deleted]
                    self.assertEqual(census.verify_witness(lifted, subset, deleted), n-2)
                count += 1
        self.assertEqual(count, 1098)
        print(json.dumps({"invalid_gadget_inputs": count}), flush=True)

    def test_abelian_cosets_and_srg_neighborhoods(self):
        for n in (6, 8, 9, 10, 12, 14):
            divisor = next(d for d in range(2, n) if n % d == 0)
            subset = [u for u in range(n) if u % divisor == 1]
            self.assertGreaterEqual(len(subset)**2, n)
            for mask in range(1 << (n//2)):
                rows = census.circulant(n, mask)
                census.verify_witness(rows, subset)
        # Rook graph on 3x3: strongly regular (9,4,1,2).
        rows = [sum(1 << v for v in range(9) if u != v and (u//3 == v//3 or u%3 == v%3))
                for u in range(9)]
        for v in range(9):
            neighbors = [u for u in range(9) if (rows[v] >> u) & 1]
            nonneighbors = [u for u in range(9) if u != v and not (rows[v] >> u) & 1]
            self.assertEqual(census.verify_witness(rows, neighbors, v), 1)
            self.assertEqual(census.verify_witness(rows, nonneighbors, v), 2)

    def test_homogeneous_templates_on_irregular_hosts(self):
        def symmetric(code, types, diagonal):
            pairs = (itertools.combinations_with_replacement(range(types), 2) if diagonal
                     else itertools.combinations(range(types), 2))
            matrix = [[0]*types for _ in range(types)]
            for bit, (a, b) in enumerate(pairs):
                matrix[a][b] = matrix[b][a] = (code >> bit) & 1
            return matrix

        def lift(host, inside, absent, present, types):
            rows = [0]*(3*types)
            for u in range(3*types):
                for v in range(u):
                    i, a = divmod(u, types)
                    j, b = divmod(v, types)
                    edge = (inside if i == j else
                            present if (host >> (i*(i-1)//2+j)) & 1 else absent)[a][b]
                    if edge:
                        rows[u] |= 1 << v
                        rows[v] |= 1 << u
            return rows

        # On three vertices only empty and complete graphs are regular.
        for types in (2, 3):
            internal_count = 1 << (types*(types-1)//2)
            crossed_count = 1 << (types*(types+1)//2)
            universal, applicable = 0, 0
            for internal_code, absent_code, present_code in itertools.product(range(internal_count), range(crossed_count), range(crossed_count)):
                inside = symmetric(internal_code, types, False)
                absent, present = symmetric(absent_code, types, True), symmetric(present_code, types, True)
                graphs = [lift(host, inside, absent, present, types) for host in range(8)]
                is_regular = [len({r.bit_count() for r in rows}) == 1 for rows in graphs]
                universal += all(is_regular)
                for host in range(1, 7):
                    if not is_regular[host]:
                        continue
                    applicable += 1
                    for kept_count in (1, 2):
                        for kept in itertools.combinations(range(3), kept_count):
                            subset = [u for u in range(3*types) if u//types in kept]
                            forbidden = types*next(v for v in range(3) if v not in kept)
                            census.verify_witness(graphs[host], subset, forbidden)
            self.assertGreater(applicable, 0)
            print(json.dumps({"types": types, "templates": internal_count*crossed_count**2,
                              "universal": universal, "irregular_hosts_regularized": applicable}), flush=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
