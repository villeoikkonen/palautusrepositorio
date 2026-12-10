from kps import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def pelaa(self):
        self._tekoaly = self._luo_tekoaly()
        super().pelaa()

    def _luo_tekoaly(self):
        return Tekoaly()

    def _tokan_siirto(self):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto
