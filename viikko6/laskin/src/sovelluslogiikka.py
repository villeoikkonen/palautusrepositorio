class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self._edellinen = 0

    def miinus(self, operandi):
        self._edellinen = self._arvo
        self._arvo = self._arvo - operandi

    def plus(self, operandi):
        self._edellinen = self._arvo
        self._arvo = self._arvo + operandi

    def nollaa(self):
        self._edellinen = self._arvo
        self._arvo = 0

    def aseta_arvo(self, arvo):
        self._arvo = arvo

    def arvo(self):
        return self._arvo

    def kumoa(self):
        self._arvo = self._edellinen

    def komento(self, komento, arvo):
        komennot = {
            "summa": self.plus,
            "erotus": self.miinus,
            "nollaus": self.nollaa,
            "kumoa": self.kumoa
        }

        if komento in komennot and arvo is not None:
            return komennot[komento]() if komento in ["nollaus", "kumoa"] else komennot[komento](arvo)