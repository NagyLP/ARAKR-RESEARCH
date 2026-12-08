"""Regression tests for CL-007 one-round compression probe. ID: ARAKR-CL007-PROBE-R1."""
import numpy as np, pytest
import cl007_one_round_probe as p

def test_round_is_bijective_both_identities():
    rng = np.random.default_rng(7)
    for _ in range(500):
        S = rng.integers(0, 2**32, size=8, dtype=np.uint64).astype(np.uint32)
        assert np.array_equal(p.round_inverse(p.round_forward(S)), S)
        assert np.array_equal(p.round_forward(p.round_inverse(S)), S)

def test_reduction_identity_random_states():
    rng = np.random.default_rng(11)
    for _ in range(2000):
        S = rng.integers(0, 2**32, size=8, dtype=np.uint64).astype(np.uint32)
        C = p.compress_one_round(S)
        assert np.array_equal(p.reconstruct_state(C, S[4]), S)
        assert p.F_of_e(np.array([S[4]], dtype=np.uint32), C)[0] == p.residual_target(C)

def test_published_counterexample_verifies():
    assert p.verify_counterexample()

def test_counterexample_states_differ():
    ce = p.COUNTEREXAMPLE
    assert ce["H1"] != ce["H2"]

def test_collision_difference_structure():
    ce = p.COUNTEREXAMPLE
    d = (np.array(ce["H1"], dtype=np.uint32) - np.array(ce["H2"], dtype=np.uint32))
    assert d[0] == d[2] and d[1] == d[3]
    assert d[4] == d[6] and d[5] == d[7]
    assert np.uint32(d[0] + d[1]) == 0 and np.uint32(d[4] + d[5]) == 0

def test_birthday_search_reproduces_a_verified_collision():
    hit = p.find_collision(seed=31415, n=1 << 18)
    assert hit is not None
    assert np.array_equal(p.compress_one_round(hit["H1"]), hit["C"])
    assert np.array_equal(p.compress_one_round(hit["H2"]), hit["C"])
    assert not np.array_equal(hit["H1"], hit["H2"])

def test_search_pair_count_matches_birthday_expectation():
    hit = p.find_collision(seed=31415, n=1 << 18)
    assert 1 <= hit["pairs"] <= 40      # expected ~ n^2 / 2^33 = 8

@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5])
def test_other_seeds_also_collide(seed):
    assert p.find_collision(seed=seed, n=1 << 18) is not None

