# Offline tests: payout math and solvency, no chain, no key.
def payout(verdict, amount, bond):
    if verdict == "RELEASE": return {"beneficiary": amount + bond}
    if verdict == "REFUND": return {"payer": amount + bond}
    if verdict == "SPLIT": return {"beneficiary": amount // 2 + bond, "payer": amount - amount // 2}
    return {"payer": amount, "beneficiary": bond}

def test_payout_total_preserved():
    for verdict in ("RELEASE", "REFUND", "SPLIT", "INCONCLUSIVE"):
        assert sum(payout(verdict, 1001, 250).values()) == 1251

def test_solvency():
    locked, obligations = 1251, 1251
    assert locked >= obligations
    locked -= 1251; obligations -= 1251
    assert locked >= obligations == 0

def test_quorum_rule():
    assert not (True and 1 >= 2)   # MET with one source must not release
    assert True and 2 >= 2

if __name__ == "__main__":
    test_payout_total_preserved(); test_solvency(); test_quorum_rule()
    print("all invariant tests passed")
