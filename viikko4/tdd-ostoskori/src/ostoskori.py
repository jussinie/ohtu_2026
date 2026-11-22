from tuote import Tuote

class Ostoskori:
    def __init__(self):
        self._hinta = 0
        self._tavaroita = 0

    def tavaroita_korissa(self):
        return self._tavaroita

    def hinta(self):
        return self._hinta

    def lisaa_tuote(self, lisattava: Tuote):
        self._hinta += lisattava.hinta()
        self._tavaroita += 1

    def poista_tuote(self, poistettava: Tuote):
        pass

    def tyhjenna(self):
        pass

    def ostokset(self):
        pass
