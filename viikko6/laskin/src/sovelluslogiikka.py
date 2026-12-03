class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo

    def miinus(self, operandi):
        self._arvo = self._arvo - operandi

    def plus(self, operandi):
        self._arvo = self._arvo + operandi

    def nollaa(self):
        self._arvo = 0

    def aseta_arvo(self, arvo):
        self._arvo = arvo

    def arvo(self):
        return self._arvo

    def komento(self, komento, arvo):
        komennot = {
            "summa": self.plus,
            "erotus": self.miinus,
            "nollaus": self.nollaa
            #"kumoa": self.kumoa
        }

        if komento in komennot:
            return komennot[komento]() if komento == "nollaus" else komennot[komento](arvo)