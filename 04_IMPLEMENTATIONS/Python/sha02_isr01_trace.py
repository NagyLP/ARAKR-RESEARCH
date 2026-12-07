"""Generate and validate the ISR01-1.0 Genesis SHA-256d trace bundle."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import struct
from pathlib import Path
from typing import Any

from sha02_round_trace import trace_genesis
from sha02_genesis_reference import SHA256_K
from sha256_round_inverse import forward_round, message_schedule_words, round_terms

SCHEMA_VERSION = "ISR01-1.0"
RUN_ID = "GENESIS-TRACE-01"
INPUT_ID = "BITCOIN-GENESIS"
IMPLEMENTATION_ID = "PYTHON-REFERENCE"
IMPLEMENTATION_VERSION = "1.0.0"
PATCH_ID = "ISR01-GENESIS-TRACE-1"
HEX_WORD = re.compile(r"^[0-9a-f]{8}$")
REQUIRED_RECORD_FIELDS = {
    "schema_version", "run_id", "input_id", "implementation_id",
    "compression_id", "round_index", "state_before", "W", "K", "T1",
    "T2", "state_after",
}


class TraceValidationError(ValueError):
    """First-failure exception with compression, round and field context."""


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode("utf-8")


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _entry(name: str, data: bytes) -> dict[str, Any]:
    return {"filename": name, "file_size": len(data), "file_checksum": _sha(data)}


def _hex_state(state: tuple[int, ...]) -> list[str]:
    return [f"{word:08x}" for word in state]


def _split_state(state_hex: str) -> list[str]:
    if len(state_hex) != 64:
        raise ValueError(f"Expected 64 state hex characters, observed {len(state_hex)}")
    return [state_hex[i:i + 8] for i in range(0, 64, 8)]


def _fail(compression: str, round_index: int | str, field: str, expected: Any, observed: Any) -> None:
    raise TraceValidationError(
        f"compression={compression} round={round_index} field={field} "
        f"expected={expected!r} observed={observed!r}"
    )


def _read_state(value: Any, compression: str, round_index: int | str, field: str) -> tuple[int, ...]:
    if not isinstance(value, list) or len(value) != 8:
        _fail(compression, round_index, field, "array of 8 hex words", value)
    words = []
    for index, word in enumerate(value):
        if not isinstance(word, str) or not HEX_WORD.fullmatch(word):
            _fail(compression, round_index, f"{field}[{index}]", "8 lowercase hex chars", word)
        words.append(int(word, 16))
    return tuple(words)


def generate_isr01_run(output_dir: Path, source_revision: str | None = None) -> dict[str, Any]:
    """Generate three 64-round files, schedules, summaries and integrity metadata."""
    source = trace_genesis()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    source_revision = source_revision or os.environ.get("GITHUB_SHA", "working-tree-unpinned")
    files: dict[str, bytes] = {"input.bin": source["header"]}
    summaries = []

    for index in range(3):
        rows = source["records"][index * 64:(index + 1) * 64]
        compression_id = f"GENESIS_CMP_{index + 1:02d}"
        schedule = [row["message_schedule_word"] for row in rows]
        trace_rows = []
        for row in rows:
            trace_rows.append({
                "schema_version": SCHEMA_VERSION,
                "run_id": RUN_ID,
                "input_id": INPUT_ID,
                "implementation_id": IMPLEMENTATION_ID,
                "compression_id": compression_id,
                "round_index": row["round_index"],
                "state_before": _split_state(row["state_before"]),
                "W": row["message_schedule_word"],
                "K": row["round_constant"],
                "T1": row["t1"],
                "T2": row["t2"],
                "state_after": _split_state(row["state_after"]),
            })

        trace_name = f"compression_{index + 1:02d}.jsonl"
        schedule_name = f"schedule_{index + 1:02d}.json"
        trace_bytes = b"".join(
            (json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")
            for record in trace_rows
        )
        files[trace_name] = trace_bytes
        files[schedule_name] = _json_bytes({
            "schema_version": SCHEMA_VERSION,
            "compression_id": compression_id,
            "word_count": 64,
            "words": schedule,
        })

        initial = source["states"][index] if index < 2 else source["states"][0]
        output_state = source["states"][index + 1]
        final_working = tuple(int(word, 16) for word in trace_rows[-1]["state_after"])
        summaries.append({
            "compression_id": compression_id,
            "block_index": rows[0]["block_index"],
            "hash_stage": rows[0]["hash_stage"],
            "input_block_hex": source["blocks"][index].hex(),
            "input_block_length": 64,
            "initial_chaining_state": _hex_state(initial),
            "final_working_state": _hex_state(final_working),
            "feed_forward_input": _hex_state(initial),
            "feed_forward_output": _hex_state(output_state),
            "digest_bytes": struct.pack(">8I", *output_state).hex(),
            "trace_record_count": 64,
            "trace_integrity_hash": _sha(trace_bytes),
            "trace_file": trace_name,
            "schedule_file": schedule_name,
        })

    files["compression_summaries.json"] = _json_bytes({
        "schema_version": SCHEMA_VERSION, "run_id": RUN_ID, "compressions": summaries
    })
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "run_id": RUN_ID,
        "input_id": INPUT_ID,
        "implementation_id": IMPLEMENTATION_ID,
        "checksum_algorithm": "SHA-256",
        "implementation_version": IMPLEMENTATION_VERSION,
        "source_revision": source_revision,
        "instrumentation_patch_identifier": PATCH_ID,
        "files": [_entry(name, data) for name, data in sorted(files.items())],
    }
    files["manifest.json"] = _json_bytes(manifest)
    for name, data in files.items():
        (output_dir / name).write_bytes(data)
    integrity = {
        "schema_version": SCHEMA_VERSION,
        "checksum_algorithm": "SHA-256",
        "files": [_entry(name, data) for name, data in sorted(files.items())],
        "integrity_file_excludes_itself": True,
    }
    (output_dir / "integrity.json").write_bytes(_json_bytes(integrity))
    validate_isr01_run(output_dir)
    return manifest


def validate_isr01_run(output_dir: Path) -> bool:
    """Fail-fast validation of raw input, artifacts, schedules, rounds and feed-forward."""
    root = Path(output_dir)
    required = {
        "input.bin", "compression_01.jsonl", "compression_02.jsonl",
        "compression_03.jsonl", "schedule_01.json", "schedule_02.json",
        "schedule_03.json", "compression_summaries.json", "manifest.json", "integrity.json",
    }
    for name in sorted(required):
        if not (root / name).is_file():
            _fail("RUN", "NA", "file", name, "missing")

    source = trace_genesis()
    raw_input = (root / "input.bin").read_bytes()
    if raw_input != source["header"] or len(raw_input) != 80:
        _fail("RUN", "NA", "input.bin", source["header"].hex(), raw_input.hex())

    try:
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        integrity = json.loads((root / "integrity.json").read_text(encoding="utf-8"))
        summary_doc = json.loads((root / "compression_summaries.json").read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        _fail("RUN", "NA", "metadata_json", "valid UTF-8 JSON", str(exc))

    for name, document in (("manifest", manifest), ("integrity", integrity), ("summaries", summary_doc)):
        if document.get("schema_version") != SCHEMA_VERSION:
            _fail("RUN", "NA", name + ".schema_version", SCHEMA_VERSION, document.get("schema_version"))
    for name, document in (("manifest", manifest), ("integrity", integrity)):
        if document.get("checksum_algorithm") != "SHA-256":
            _fail("RUN", "NA", name + ".checksum_algorithm", "SHA-256", document.get("checksum_algorithm"))
    for field in ("implementation_version", "source_revision", "instrumentation_patch_identifier"):
        if not isinstance(manifest.get(field), str) or not manifest[field].strip():
            _fail("RUN", "NA", "manifest." + field, "non-empty string", manifest.get(field))

    data_files = required - {"manifest.json", "integrity.json"}
    all_files = required - {"integrity.json"}
    for label, entries, expected_names in (
        ("manifest", manifest.get("files"), data_files),
        ("integrity", integrity.get("files"), all_files),
    ):
        if not isinstance(entries, list) or not all(isinstance(item, dict) for item in entries):
            _fail("RUN", "NA", label + ".files", "list of file entries", entries)
        names = {item.get("filename") for item in entries}
        if names != expected_names:
            _fail("RUN", "NA", label + ".files", sorted(expected_names), sorted(str(x) for x in names))
        for item in entries:
            filename = item.get("filename")
            if not isinstance(filename, str) or filename not in required:
                _fail("RUN", "NA", label + ".filename", "known run artifact", filename)
            observed = _entry(filename, (root / filename).read_bytes())
            for key in ("file_size", "file_checksum"):
                if item.get(key) != observed[key]:
                    _fail("RUN", "NA", filename + "." + key, item.get(key), observed[key])

    compressions = summary_doc.get("compressions")
    if not isinstance(compressions, list) or len(compressions) != 3:
        _fail("RUN", "NA", "compressions", 3, compressions)

    expected_initials = (source["states"][0], source["states"][1], source["states"][0])
    expected_outputs = (source["states"][1], source["states"][2], source["states"][3])
    expected_stages = ("sha256_first", "sha256_first", "sha256_second")

    for index, summary in enumerate(compressions):
        cid = f"GENESIS_CMP_{index + 1:02d}"
        if summary.get("compression_id") != cid:
            _fail(cid, "NA", "compression_id", cid, summary.get("compression_id"))
        trace_name, schedule_name = f"compression_{index + 1:02d}.jsonl", f"schedule_{index + 1:02d}.json"
        if summary.get("trace_file") != trace_name:
            _fail(cid, "NA", "trace_file", trace_name, summary.get("trace_file"))
        if summary.get("schedule_file") != schedule_name:
            _fail(cid, "NA", "schedule_file", schedule_name, summary.get("schedule_file"))
        if summary.get("hash_stage") != expected_stages[index]:
            _fail(cid, "NA", "hash_stage", expected_stages[index], summary.get("hash_stage"))
        if summary.get("block_index") != (index if index < 2 else 0):
            _fail(cid, "NA", "block_index", index if index < 2 else 0, summary.get("block_index"))

        block_hex = source["blocks"][index].hex()
        if summary.get("input_block_hex") != block_hex or summary.get("input_block_length") != 64:
            _fail(cid, "NA", "input_block", {"hex": block_hex, "length": 64},
                  {"hex": summary.get("input_block_hex"), "length": summary.get("input_block_length")})

        trace_bytes = (root / trace_name).read_bytes()
        if _sha(trace_bytes) != summary.get("trace_integrity_hash"):
            _fail(cid, "NA", "trace_integrity_hash", summary.get("trace_integrity_hash"), _sha(trace_bytes))
        lines = trace_bytes.splitlines()
        if len(lines) != 64 or summary.get("trace_record_count") != 64:
            _fail(cid, "NA", "trace_record_count", 64, len(lines))

        schedule = json.loads((root / schedule_name).read_text(encoding="utf-8"))
        if schedule.get("schema_version") != SCHEMA_VERSION:
            _fail(cid, "NA", "schedule.schema_version", SCHEMA_VERSION, schedule.get("schema_version"))
        if schedule.get("compression_id") != cid or schedule.get("word_count") != 64:
            _fail(cid, "NA", "schedule.metadata", [cid, 64],
                  [schedule.get("compression_id"), schedule.get("word_count")])
        expected_words = [f"{word:08x}" for word in message_schedule_words(source["blocks"][index])]
        if schedule.get("words") != expected_words:
            _fail(cid, "NA", "schedule.words", expected_words, schedule.get("words"))

        records = []
        for round_index, line in enumerate(lines):
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                _fail(cid, round_index, "json", "valid JSON object", str(exc))
            records.append(record)
            if not isinstance(record, dict) or set(record) != REQUIRED_RECORD_FIELDS:
                _fail(cid, round_index, "fields", sorted(REQUIRED_RECORD_FIELDS),
                      sorted(record) if isinstance(record, dict) else type(record).__name__)
            metadata = {
                "schema_version": SCHEMA_VERSION, "run_id": RUN_ID, "input_id": INPUT_ID,
                "implementation_id": IMPLEMENTATION_ID, "compression_id": cid,
            }
            for field, expected in metadata.items():
                if record[field] != expected:
                    _fail(cid, round_index, field, expected, record[field])
            if type(record["round_index"]) is not int or record["round_index"] != round_index:
                _fail(cid, round_index, "round_index", round_index, record["round_index"])
            before = _read_state(record["state_before"], cid, round_index, "state_before")
            after = _read_state(record["state_after"], cid, round_index, "state_after")
            for field in ("W", "K", "T1", "T2"):
                if not isinstance(record[field], str) or not HEX_WORD.fullmatch(record[field]):
                    _fail(cid, round_index, field, "8 lowercase hex chars", record[field])
            expected_w = expected_words[round_index]
            expected_k = f"{SHA256_K[round_index]:08x}"
            if record["W"] != expected_w:
                _fail(cid, round_index, "W", expected_w, record["W"])
            if record["K"] != expected_k:
                _fail(cid, round_index, "K", expected_k, record["K"])
            t1, t2 = round_terms(before, int(record["W"], 16), int(record["K"], 16))
            if record["T1"] != f"{t1:08x}":
                _fail(cid, round_index, "T1", f"{t1:08x}", record["T1"])
            if record["T2"] != f"{t2:08x}":
                _fail(cid, round_index, "T2", f"{t2:08x}", record["T2"])
            expected_after = forward_round(before, int(record["W"], 16), int(record["K"], 16))
            if after != expected_after:
                _fail(cid, round_index, "state_after", _hex_state(expected_after), record["state_after"])
            if round_index and record["state_before"] != records[round_index - 1]["state_after"]:
                _fail(cid, round_index, "state_before", records[round_index - 1]["state_after"],
                      record["state_before"])

        initial = _read_state(summary.get("initial_chaining_state"), cid, 0, "initial_chaining_state")
        final_work = _read_state(summary.get("final_working_state"), cid, 63, "final_working_state")
        feed_in = _read_state(summary.get("feed_forward_input"), cid, "POST", "feed_forward_input")
        feed_out = _read_state(summary.get("feed_forward_output"), cid, "POST", "feed_forward_output")
        for field, observed, expected in (
            ("initial_chaining_state", initial, expected_initials[index]),
            ("feed_forward_input", feed_in, expected_initials[index]),
            ("feed_forward_output", feed_out, expected_outputs[index]),
        ):
            if observed != expected:
                _fail(cid, "POST", field, _hex_state(expected), _hex_state(observed))
        if _read_state(records[0]["state_before"], cid, 0, "state_before") != initial:
            _fail(cid, 0, "state_before", _hex_state(initial), records[0]["state_before"])
        if _read_state(records[-1]["state_after"], cid, 63, "state_after") != final_work:
            _fail(cid, 63, "final_working_state", _hex_state(final_work), summary.get("final_working_state"))
        recomputed = tuple((x + y) & 0xFFFFFFFF for x, y in zip(feed_in, final_work))
        if recomputed != feed_out:
            _fail(cid, "POST", "feed_forward_output", _hex_state(recomputed), _hex_state(feed_out))
        digest_bytes = struct.pack(">8I", *feed_out).hex()
        if summary.get("digest_bytes") != digest_bytes:
            _fail(cid, "POST", "digest_bytes", digest_bytes, summary.get("digest_bytes"))

    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and validate the ISR01 Genesis SHA-256d trace bundle.")
    parser.add_argument("--output-dir", type=Path, default=Path("build/isr01-genesis-trace"))
    parser.add_argument("--source-revision", default=None)
    args = parser.parse_args()
    manifest = generate_isr01_run(args.output_dir, args.source_revision)
    print("compression_count=3")
    print(f"round_records={3 * 64}")
    print(f"source_revision={manifest['source_revision']}")
    print(f"run_directory={args.output_dir.as_posix()}")
    print("RESULT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
