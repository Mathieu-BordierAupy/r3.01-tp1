from monApp.models import Livre


def test_auteur_init():
    livre = Livre(22.5, "Cricri DAL", "https://blog.mathiol.com", "icon.svg.webp", 0)
    assert livre.Prix == 22.5
    assert livre.Titre == "Cricri DAL"
    assert livre.Url == "https://blog.mathiol.com"
    assert livre.Img == "icon.svg.webp"
    assert livre.auteur_id == 0


def test_auteur_getters_setters():
    livre = Livre(22.5, "Cricri DAL", "https://blog.mathiol.com", "icon.svg.webp", 0)
    assert livre.get_titre() == "Cricri DAL"
    livre.set_titre("CDAL")
    assert livre.get_titre() == "CDAL"

    assert livre.get_prix() == 22.5
    livre.set_prix(69.69)
    assert livre.get_prix() == 69.69

    assert livre.get_url() == "https://blog.mathiol.com"
    livre.set_url("gogle.com")
    assert livre.get_url() == "gogle.com"

    assert livre.get_img() == "icon.svg.webp"
    livre.set_img("IMG_1606.jpeg")
    assert livre.get_img() == "IMG_1606.jpeg"


def test_auteur_idL():
    livre = Livre(22.5, "Cricri DAL", "https://blog.mathiol.com", "icon.svg.webp", 0)
    assert livre.get_idL() is None
    livre.set_idL(1)
    assert livre.get_idL() == 1


def test_toString():
    livre = Livre(22.5, "Cricri DAL", "https://blog.mathiol.com", "icon.svg.webp", 0)
    livre.set_idL(2)
    assert (
        livre.__repr__()
        == "<Livre (2) 22.50 Cricri DAL https://blog.mathiol.com icon.svg.webp>"
    )
