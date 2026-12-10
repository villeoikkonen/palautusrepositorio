from kps_tekoaly import KPSTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSTekoaly):
    def _luo_tekoaly(self):
        return TekoalyParannettu(10)

    def _muista_pelaajan_siirto(self, siirto):
        self._tekoaly.aseta_siirto(siirto)
