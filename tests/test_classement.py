from gestion_notes.__main__ import main
from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_ex_aequo_ordre_alphabetique():
    etudiants = {"Zara": [15, 15], "Abena": [15, 15], "Carine": [18, 18]}
    resultat = classer(etudiants)
    assert resultat == [
        (1, "Carine", 18),
        (2, "Abena", 15),
        (3, "Zara", 15),
    ]


def test_cli_tri_nom(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Zoe;10;12\nAbena;14;16\n", encoding="utf-8")
    main([str(fichier), "--tri", "nom"])
    sortie = capsys.readouterr().out.strip().splitlines()
    assert "Abena" in sortie[0]
    assert "Zoe" in sortie[1]
