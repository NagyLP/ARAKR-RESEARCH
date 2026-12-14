from __future__ import annotations

import hashlib
import unittest

from sha256d_graph_model import (
    K,
    build_bitcoin_genesis_graph,
    build_sha256d_graph,
    bitcoin_genesis_header,
    compression_module_count,
    message_schedule,
    pad_sha256,
    round_node_count,
    tensor_factor_catalogue,
)

GENESIS_RAW = "6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000"
GENESIS_DISPLAYED = "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"

class TestSha256dGraphModel(unittest.TestCase):
    def test_padding_boundaries(self):
        expected_blocks = {0: 1, 1: 1, 55: 1, 56: 2, 63: 2, 64: 2, 65: 2, 80: 2, 120: 3}
        for size, count in expected_blocks.items():
            blocks = pad_sha256(bytes((i & 0xFF) for i in range(size)))
            self.assertEqual(len(blocks), count, f"length={size}")
            self.assertTrue(all(len(block) == 64 for block in blocks))
            self.assertEqual(int.from_bytes(blocks[-1][-8:], "big"), size * 8)

    def test_schedule_known_prefix_and_length(self):
        block = pad_sha256(b"abc")[0]
        schedule = message_schedule(block)
        self.assertEqual(len(schedule), 64)
        self.assertEqual(schedule[0], 0x61626380)
        self.assertEqual(schedule[1], 0x00000000)
        self.assertEqual(schedule[15], 0x00000018)
        for value in schedule:
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 0xFFFFFFFF)

    def test_genesis_exact_three_compressions_and_192_rounds(self):
        graph = build_bitcoin_genesis_graph()
        header = bitcoin_genesis_header()
        self.assertEqual(len(header), 80)
        self.assertEqual(compression_module_count(graph), 3)
        self.assertEqual(round_node_count(graph), 192)
        self.assertEqual(graph.raw_digest_hex, GENESIS_RAW)
        self.assertEqual(graph.displayed_digest_hex, GENESIS_DISPLAYED)
        self.assertEqual(
            graph.raw_digest_hex,
            hashlib.sha256(hashlib.sha256(header).digest()).hexdigest(),
        )
        self.assertEqual(graph.to_dict()["compression_count"], 3)
        self.assertEqual(graph.to_dict()["round_count"], 192)

    def test_graph_is_dag_and_all_edges_resolve(self):
        graph = build_bitcoin_genesis_graph()
        graph.validate()
        ids = {node.node_id for node in graph.nodes}
        self.assertEqual(len(ids), len(graph.nodes))
        self.assertTrue(all(edge.source in ids and edge.target in ids for edge in graph.edges))
        self.assertTrue(graph.to_dot().startswith("digraph SHA256d {"))
        self.assertEqual(graph.to_dict()["schema_version"], "ARAKR-SHA256D-GRAPH-R1")

    def test_schedule_recurrence_dependency_edges(self):
        graph = build_bitcoin_genesis_graph()
        edges_by_target = {}
        for edge in graph.edges:
            edges_by_target.setdefault(edge.target, set()).add(edge.source)
        for prefix in ("inner.C0", "inner.C1", "outer.C0"):
            for t in range(16, 64):
                expected = {
                    f"{prefix}.W{t - 2:02d}",
                    f"{prefix}.W{t - 7:02d}",
                    f"{prefix}.W{t - 15:02d}",
                    f"{prefix}.W{t - 16:02d}",
                }
                self.assertTrue(
                    expected.issubset(edges_by_target.get(f"{prefix}.W{t:02d}", set())),
                    f"schedule dependency mismatch: {prefix} W[{t}]",
                )

    def test_round_nodes_bind_each_schedule_index_and_constant(self):
        graph = build_bitcoin_genesis_graph()
        rounds = [node for node in graph.nodes if node.kind == "round"]
        self.assertEqual(len(rounds), 192)
        for node in rounds:
            index = node.attrs["index"]
            self.assertEqual(node.attrs["W_index"], index)
            self.assertEqual(node.attrs["K_hex"], f"{K[index]:08x}")

    def test_tensor_factor_catalogue_has_exact_small_relations(self):
        factors = {factor.factor_id: factor for factor in tensor_factor_catalogue()}
        self.assertEqual(factors["XOR2"].arity, 3)
        self.assertEqual(factors["XOR2"].satisfying_assignments, 4)
        self.assertEqual(factors["CH3"].arity, 4)
        self.assertEqual(factors["CH3"].satisfying_assignments, 8)
        self.assertEqual(factors["FULL_ADDER"].arity, 5)
        self.assertEqual(factors["FULL_ADDER"].satisfying_assignments, 8)

    def test_invalid_input_type_rejected(self):
        with self.assertRaises(TypeError):
            build_sha256d_graph(bytearray(b"abc"))

if __name__ == "__main__":
    unittest.main()
