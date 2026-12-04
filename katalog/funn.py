"""Felles format for det kontrollene finner."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Funn:
    niva: str  # "feil" stopper bygget, "advarsel" gjør det ikke
    kontroll: str  # kort navn, f.eks. "referanse" eller "skjema"
    fil: str
    melding: str

    def __str__(self) -> str:
        merke = "FEIL" if self.niva == "feil" else "ADVARSEL"
        return f"[{merke}] {self.kontroll}: {self.fil}: {self.melding}"


def feil(kontroll: str, fil: str, melding: str) -> Funn:
    return Funn("feil", kontroll, fil, melding)


def advarsel(kontroll: str, fil: str, melding: str) -> Funn:
    return Funn("advarsel", kontroll, fil, melding)


def skriv_ut(funn: list[Funn]) -> tuple[int, int]:
    for f in sorted(funn, key=lambda f: (f.niva != "feil", f.fil)):
        print(f)
    antall_feil = sum(1 for f in funn if f.niva == "feil")
    antall_adv = len(funn) - antall_feil
    return antall_feil, antall_adv
