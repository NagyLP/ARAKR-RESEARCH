import hashlib, tempfile, unittest
from pathlib import Path
from sha02_192_round_trace import generate, pad, write_trace
from sha02_genesis_reference import genesis_header

class SHA02192RoundTraceTests(unittest.TestCase):
    def test_header_padding_uses_two_blocks_and_640_bit_length(self):
        blocks=pad(genesis_header()); self.assertEqual(len(blocks),2); self.assertEqual(blocks[1][-8:],(640).to_bytes(8,'big'))
    def test_second_hash_padding_uses_one_block_and_256_bit_length(self):
        blocks=pad(hashlib.sha256(genesis_header()).digest()); self.assertEqual(len(blocks),1); self.assertEqual(blocks[0][-8:],(256).to_bytes(8,'big'))
    def test_trace_has_192_contiguous_round_numbers(self):
        _,rows,_,_,_,_,_=generate(); self.assertEqual(len(rows),192); self.assertEqual([x['global_round'] for x in rows],list(range(192)))
    def test_three_block_ranges_are_contiguous(self):
        _,_,blocks,_,_,_,_=generate(); self.assertEqual([(b['first_global_round'],b['last_global_round']) for b in blocks],[(0,63),(64,127),(128,191)])
    def test_c1_c2_c3_and_displayed_hash_match_master_r1(self):
        _,_,_,c1,c2,c3,display=generate()
        self.assertEqual(c1,'bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b')
        self.assertEqual(c2,'af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d')
        self.assertEqual(c3,'6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000')
        self.assertEqual(display,'000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f')
    def test_round_snapshots_have_eight_32_bit_words(self):
        _,rows,_,_,_,_,_=generate(); self.assertTrue(all(len(x['state_before'])==64 and len(x['state_after'])==64 for x in rows))
    def test_writer_emits_192_rows_and_matching_checksums(self):
        with tempfile.TemporaryDirectory() as d:
            m=write_trace(Path(d)); p=Path(d)/'SHA02_GENESIS_192_ROUND_TRACE.csv'
            self.assertEqual(len(p.read_text().splitlines()),193)
            self.assertEqual(m['csv_sha256'],hashlib.sha256(p.read_bytes()).hexdigest())
            self.assertTrue((Path(d)/'SHA02_GENESIS_192_ROUND_TRACE.csv.gz').exists())
if __name__=='__main__': unittest.main(verbosity=2)
