from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena":, "Carine":, "Daouda":}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena":, "Carine":, "Daouda":}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_ex_aequo_ordre_alphabetique():
    etudiants = {"Zara":, "Abena":, "Carine":}
    resultat = classer(etudiants)
    assert resultat == [
        (1, "Carine", 18),
        (2, "Abena", 15),
        (3, "Zara", 15),
    ]
