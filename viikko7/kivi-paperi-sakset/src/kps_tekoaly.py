from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        self._tekoaly = tekoaly or Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")

        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return siirto
