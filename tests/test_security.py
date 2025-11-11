from app.security import hash_password, verify_password

def test_hash_and_verify_roundtrip():
    pw = "correct horse battery staple"
    h = hash_password(pw)
    assert h != pw
    assert verify_password(pw, h)
    assert not verify_password("wrong", h)
