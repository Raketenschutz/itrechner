from uebertragung import uebertragung

def test_uebertragung():
    assert uebertragung(100, 100, 0) == 8

def test_ganze_sekunden():
    assert uebertragung(80, 80, 20) == 10

def test_aufgerundet():
    assert uebertragung(80, 81, 1) == 8

def text_maximum_overhead():
    assert uebertragung(50, 10, 99) == 4000

def test_weniger_als_sekunde():
    assert uebertragung(4, 80, 5) == 1
    # 0.421

def test_leere_datei():
    assert uebertragung(0, 100, 5) == 0

def test_neg_dateigroesse():
    assert uebertragung(-100, 100, 10) == -1

def test_neg_bandbreite():
    assert uebertragung(6, -10, 10) == -1

def test_neg_overhead():
    assert uebertragung(10, 100, -10) == -1

def test_ueberschreitung_overhead():
    assert uebertragung(6, 100, 105) == -1
