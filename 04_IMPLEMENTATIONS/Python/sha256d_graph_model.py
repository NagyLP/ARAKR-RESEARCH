"""Hierarchical SHA-256d computation graph and local Boolean tensor factors.

Model: ARAKR-SHA256D-GRAPH-MODEL-R1
Scope: exact operation-level dependency graph; not a new hash implementation,
cryptanalytic attack, or full bit-level tensor-network compiler.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
from typing import Any

MASK32 = 0xFFFFFFFF
K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5,
    0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC,
    0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7,
    0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3,
    0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5,
    0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)

@dataclass(frozen=True)
class GraphNode:
    node_id: str
    kind: str
    label: str
    attrs: dict[str, Any]

@dataclass(frozen=True)
class GraphEdge:
    source: str
    target: str
    relation: str
    source_port: str = "out"
    target_port: str = "in"

@dataclass(frozen=True)
class TensorFactorSpec:
    factor_id: str
    arity: int
    relation: str
    satisfying_assignments: int
    domain: str = "{0,1}"

@dataclass
class Sha256dGraph:
    schema_version: str
    message_hex: str
    message_length_bytes: int
    raw_digest_hex: str
    displayed_digest_hex: str
    nodes: list[GraphNode]
    edges: list[GraphEdge]
    tensor_factors: list[TensorFactorSpec]

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "algorithm": "SHA-256d",
            "message_hex": self.message_hex,
            "message_length_bytes": self.message_length_bytes,
            "raw_digest_hex": self.raw_digest_hex,
            "displayed_digest_hex": self.displayed_digest_hex,
            "node_count": len(self.nodes),
            "edge_count": len(self.edges),
            "compression_count": sum(n.kind == "compression_module" for n in self.nodes),
            "round_count": sum(n.kind == "round" for n in self.nodes),
            "nodes": [asdict(n) for n in self.nodes],
            "edges": [asdict(e) for e in self.edges],
            "tensor_factors": [asdict(t) for t in self.tensor_factors],
        }

    def to_json(self, *, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), sort_keys=True, indent=indent)

    def to_dot(self) -> str:
        lines = ["digraph SHA256d {", '  rankdir="LR";']
        for node in self.nodes:
            label = (node.label + r"\n" + node.kind).replace('"', r'\"')
            lines.append(f'  "{node.node_id}" [label="{label}"];')
        for edge in self.edges:
            label = edge.relation.replace('"', r'\"')
            lines.append(f'  "{edge.source}" -> "{edge.target}" [label="{label}"];')
        lines.append("}")
        return "\n".join(lines)

    def validate(self) -> None:
        ids = [node.node_id for node in self.nodes]
        if len(ids) != len(set(ids)):
            raise ValueError("graph contains duplicate node IDs")
        known = set(ids)
        for edge in self.edges:
            if edge.source not in known or edge.target not in known:
                raise ValueError(f"edge endpoint missing: {edge.source} -> {edge.target}")
            if edge.source == edge.target:
                raise ValueError(f"self-loop at {edge.source}")
        indegree = {node_id: 0 for node_id in known}
        outgoing: dict[str, list[str]] = {node_id: [] for node_id in known}
        for edge in self.edges:
            outgoing[edge.source].append(edge.target)
            indegree[edge.target] += 1
        ready = [node_id for node_id, degree in indegree.items() if degree == 0]
        visited = 0
        while ready:
            current = ready.pop()
            visited += 1
            for successor in outgoing[current]:
                indegree[successor] -= 1
                if indegree[successor] == 0:
                    ready.append(successor)
        if visited != len(known):
            raise ValueError("graph is not acyclic")

def rotr32(x: int, n: int) -> int:
    x &= MASK32
    return ((x >> n) | (x << (32 - n))) & MASK32

def small_sigma0(x: int) -> int:
    return rotr32(x, 7) ^ rotr32(x, 18) ^ (x >> 3)

def small_sigma1(x: int) -> int:
    return rotr32(x, 17) ^ rotr32(x, 19) ^ (x >> 10)

def pad_sha256(message: bytes) -> tuple[bytes, ...]:
    if not isinstance(message, bytes):
        raise TypeError("message must be bytes")
    bit_length = len(message) * 8
    padded = message + b"\x80"
    zero_count = (56 - (len(padded) % 64)) % 64
    padded += b"\x00" * zero_count + bit_length.to_bytes(8, "big")
    if len(padded) % 64:
        raise AssertionError("internal padding error")
    return tuple(padded[i:i + 64] for i in range(0, len(padded), 64))

def message_schedule(block: bytes) -> tuple[int, ...]:
    if not isinstance(block, bytes) or len(block) != 64:
        raise ValueError("SHA-256 schedule input must be exactly 64 bytes")
    words = [int.from_bytes(block[i:i + 4], "big") for i in range(0, 64, 4)]
    for t in range(16, 64):
        value = (
            small_sigma1(words[t - 2]) + words[t - 7]
            + small_sigma0(words[t - 15]) + words[t - 16]
        ) & MASK32
        words.append(value)
    return tuple(words)

def sha256d_reference(message: bytes) -> bytes:
    first = hashlib.sha256(message).digest()
    return hashlib.sha256(first).digest()

def tensor_factor_catalogue() -> list[TensorFactorSpec]:
    return [
        TensorFactorSpec("XOR2", 3, "z = x XOR y", 4),
        TensorFactorSpec("AND2", 3, "z = x AND y", 4),
        TensorFactorSpec("NOT1", 2, "z = NOT x", 2),
        TensorFactorSpec("CH3", 4, "z = (x AND y) XOR ((NOT x) AND w)", 8),
        TensorFactorSpec("MAJ3", 4, "z = majority(x,y,w)", 8),
        TensorFactorSpec("FULL_ADDER", 5,
                         "x + y + carry_in = sum + 2*carry_out over {0,1}", 8),
    ]

class _Builder:
    def __init__(self) -> None:
        self.nodes: list[GraphNode] = []
        self.edges: list[GraphEdge] = []
        self._ids: set[str] = set()

    def node(self, node_id: str, kind: str, label: str, **attrs: Any) -> str:
        if node_id in self._ids:
            raise ValueError(f"duplicate node id: {node_id}")
        self._ids.add(node_id)
        self.nodes.append(GraphNode(node_id, kind, label, attrs))
        return node_id

    def edge(self, source: str, target: str, relation: str,
             source_port: str = "out", target_port: str = "in") -> None:
        self.edges.append(GraphEdge(source, target, relation, source_port, target_port))

    def compression(self, prefix: str, block: bytes, input_state_node: str,
                    block_node: str, module_role: str, block_index: int) -> str:
        module_id = self.node(
            prefix, "compression_module", f"{module_role} compression {block_index}",
            rounds=64, block_hex=block.hex(), word_bits=32, arithmetic="mod 2^32",
        )
        self.edge(input_state_node, module_id, "module_initial_state")
        self.edge(block_node, module_id, "module_message_block")
        schedule = message_schedule(block)
        schedule_nodes: list[str] = []
        for t, value in enumerate(schedule):
            node_id = self.node(
                f"{prefix}.W{t:02d}", "message_word" if t < 16 else "schedule_word",
                f"W[{t}]", index=t, value_hex=f"{value:08x}",
                recurrence=("BE32(block[4t:4t+4])" if t < 16 else
                    "sigma1(W[t-2])+W[t-7]+sigma0(W[t-15])+W[t-16] mod 2^32"),
                parent=prefix,
            )
            schedule_nodes.append(node_id)
            self.edge(module_id, node_id, "contains_schedule_node")
            if t < 16:
                self.edge(block_node, node_id, "extract_big_endian_word")
            else:
                for prior in (t - 2, t - 7, t - 15, t - 16):
                    self.edge(schedule_nodes[prior], node_id, "schedule_dependency")
        previous_round: str | None = None
        for t in range(64):
            round_id = self.node(
                f"{prefix}.R{t:02d}", "round", f"Round {t}",
                index=t, K_hex=f"{K[t]:08x}", W_index=t,
                equations=[
                    "T1=h+Sigma1(e)+Ch(e,f,g)+K[t]+W[t]",
                    "T2=Sigma0(a)+Maj(a,b,c)",
                    "S_next=(T1+T2,a,b,c,d+T1,e,f,g)",
                ],
                word_bits=32, arithmetic="mod 2^32", parent=prefix,
            )
            self.edge(module_id, round_id, "contains_round_node")
            if t == 0:
                self.edge(input_state_node, round_id, "round_input_state")
            else:
                assert previous_round is not None
                self.edge(previous_round, round_id, "previous_round_state")
            self.edge(schedule_nodes[t], round_id, "round_message_word")
            previous_round = round_id
        feedforward = self.node(
            f"{prefix}.feedforward", "feedforward", f"{module_role} feed-forward {block_index}",
            equation="H_out[i] = H_in[i] + S_64[i] mod 2^32", state_words=8, parent=prefix,
        )
        self.edge(module_id, feedforward, "contains_feedforward")
        assert previous_round is not None
        self.edge(input_state_node, feedforward, "initial_chaining_state")
        self.edge(previous_round, feedforward, "final_working_state")
        return feedforward

def build_sha256d_graph(message: bytes) -> Sha256dGraph:
    if not isinstance(message, bytes):
        raise TypeError("message must be bytes")
    inner_blocks = pad_sha256(message)
    builder = _Builder()
    source = builder.node("message.input", "message_bytes", "Original message",
                          message_hex=message.hex(), byte_length=len(message))
    inner_padding = builder.node(
        "inner.padding", "padding", "Inner SHA-256 padding",
        padded_length_bytes=sum(len(block) for block in inner_blocks),
        block_count=len(inner_blocks), message_bit_length=len(message) * 8,
    )
    builder.edge(source, inner_padding, "sha256_padding_input")
    initial_state = builder.node("inner.IV", "initial_state", "Inner SHA-256 IV",
                                 words=[f"{word:08x}" for word in IV])
    chain_node = initial_state
    last_state: str | None = None
    for index, block in enumerate(inner_blocks):
        block_node = builder.node(
            f"inner.pad_block{index}", "padded_block", f"Inner padded block {index}",
            block_hex=block.hex(), byte_length=64,
        )
        builder.edge(inner_padding, block_node, "emits_padded_block")
        feedforward = builder.compression(
            f"inner.C{index}", block, chain_node, block_node, "inner", index
        )
        state_out = builder.node(
            f"inner.H{index + 1}", "chaining_state", f"Inner chaining state {index + 1}",
            source_compression=f"inner.C{index}.feedforward",
        )
        builder.edge(feedforward, state_out, "feedforward_output")
        chain_node = state_out
        last_state = state_out

    assert last_state is not None
    inner_digest_bytes = hashlib.sha256(message).digest()
    inner_digest = builder.node(
        "inner.digest", "digest_serialization", "Inner digest serialization",
        byte_length=32, byte_order="big", digest_hex=inner_digest_bytes.hex(),
    )
    builder.edge(last_state, inner_digest, "serialize_eight_words_big_endian")

    outer_blocks = pad_sha256(inner_digest_bytes)
    if len(outer_blocks) != 1:
        raise AssertionError("SHA-256 outer digest must pad to one block")
    outer_padding = builder.node(
        "outer.padding", "padding", "Outer SHA-256 padding",
        message_length_bytes=32, message_bit_length=256, block_count=1,
    )
    builder.edge(inner_digest, outer_padding, "outer_hash_input")
    outer_block = builder.node(
        "outer.pad_block0", "padded_block", "Outer padded block 0",
        block_hex=outer_blocks[0].hex(), byte_length=64,
    )
    builder.edge(outer_padding, outer_block, "emits_padded_block")
    outer_iv = builder.node("outer.IV", "initial_state", "Outer SHA-256 IV",
                            words=[f"{word:08x}" for word in IV])
    outer_feedforward = builder.compression(
        "outer.C0", outer_blocks[0], outer_iv, outer_block, "outer", 0
    )
    outer_state = builder.node(
        "outer.H1", "chaining_state", "Outer final chaining state",
        source_compression="outer.C0.feedforward",
    )
    builder.edge(outer_feedforward, outer_state, "feedforward_output")
    raw_digest = sha256d_reference(message)
    output = builder.node(
        "digest.output", "digest_output", "Final SHA-256d digest",
        byte_length=32, byte_order="big",
        raw_digest_hex=raw_digest.hex(),
        displayed_digest_hex=raw_digest[::-1].hex(),
    )
    builder.edge(outer_state, output, "serialize_eight_words_big_endian")

    result = Sha256dGraph(
        schema_version="ARAKR-SHA256D-GRAPH-R1",
        message_hex=message.hex(),
        message_length_bytes=len(message),
        raw_digest_hex=raw_digest.hex(),
        displayed_digest_hex=raw_digest[::-1].hex(),
        nodes=builder.nodes,
        edges=builder.edges,
        tensor_factors=tensor_factor_catalogue(),
    )
    result.validate()
    return result

def bitcoin_genesis_header() -> bytes:
    return bytes.fromhex(
        "01000000" + "00" * 32
        + "3ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a"
        + "29ab5f49" + "ffff001d" + "1dac2b7c"
    )

def build_bitcoin_genesis_graph() -> Sha256dGraph:
    return build_sha256d_graph(bitcoin_genesis_header())

def compression_module_count(graph: Sha256dGraph) -> int:
    return sum(node.kind == "compression_module" for node in graph.nodes)

def round_node_count(graph: Sha256dGraph) -> int:
    return sum(node.kind == "round" for node in graph.nodes)
