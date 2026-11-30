from gestion_notes.__main__ import main
from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_cli_tri_nom(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Zoe;10;12\nAbena;14;16\n", encoding="utf-8")
    main([str(fichier), "--tri", "nom"])
    sortie = capsys.readouterr().out.strip().splitlines()
    assert "Abena" in sortie[0]
    assert "Zoe" in sortie[1]


def test_cli_affiche_admis_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out.strip().splitlines()
    assert sortie[0].endswith("Admis")
    assert sortie[1].endswith("Ajourné")

