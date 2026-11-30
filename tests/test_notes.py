import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_moyenne_liste_vide():
    with pytest.raises(ValueError, match="liste de notes vide"):
        moyenne([])


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)




def test_mention_excellent():
    assert mention(17.99) == "Très bien"
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"


def test_moyenne_ponderee():
    assert moyenne([10, 15], [1, 3]) == 13.75
    assert moyenne([12, 14, 16], [2, 1, 1]) == 13.5


def test_moyenne_ponderee_erreurs():
    import pytest

    with pytest.raises(ValueError):
        moyenne([10, 15], [1])
    with pytest.raises(ValueError):
        moyenne([10, 15], [0, 0])
