import numpy as np, pytest
import cl007_two_round_probe as p

def test_counterexample_verifies():
    assert p.verify()

def test_states_differ():
    assert p.COUNTEREXAMPLE_R2["H1"] != p.COUNTEREXAMPLE_R2["H2"]

def test_delta_lemma():
    ce = p.COUNTEREXAMPLE_R2
    d = np.array(ce["H1"],dtype=np.uint32) - np.array(ce["H2"],dtype=np.uint32)
    for i,j in ((0,2),(1,3),(4,6),(5,7)):
        assert np.uint32(d[i]+d[j]) == 0

def test_elim2_exact_on_random_states():
    rng = np.random.default_rng(11)
    for _ in range(2000):
        S = rng.integers(0,2**32,size=8,dtype=np.uint64).astype(np.uint32)
        C = p.compress2(S)
        assert np.array_equal(p.elim2(C,S[4],S[5]), S)

def test_phi_reproduces_c1_c2():
    rng = np.random.default_rng(12)
    for _ in range(200):
        S = rng.integers(0,2**32,size=8,dtype=np.uint64).astype(np.uint32)
        C = p.compress2(S)
        a,b = p.phi(np.array([S[4]],dtype=np.uint32), np.array([S[5]],dtype=np.uint32), C[2:])
        assert a[0]==C[0] and b[0]==C[1]

  
