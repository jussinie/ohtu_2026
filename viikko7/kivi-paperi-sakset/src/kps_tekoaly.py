from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        super().__init__()
        self._tekoaly = tekoaly or Tekoaly()

    def _valitse_toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._tekoaly.anna_siirto()
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return siirto

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._valitse_toisen_siirto(ensimmaisen_siirto)
        print(f"Tietokone valitsi: {siirto}")
        return siirto

