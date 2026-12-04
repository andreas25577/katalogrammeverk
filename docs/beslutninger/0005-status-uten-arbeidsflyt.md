# 0005: Begrepsstatus uten fastsatt arbeidsflyt

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
SKOS-AP-NO-Begrep har en statusegenskap. Det er ikke bestemt hvordan status skal endres og godkjennes,
for eksempel om det skal skje gjennom pull request med pålagt godkjenner.

## Beslutning
Status er et vanlig felt (`kandidat`, `gjeldende`, `foreldet`, `tilbaketrukket`) som kobles til EUs vokabular.
Rammeverket innfører ingen arbeidsflyt, ingen CODEOWNERS for begreper og ingen regler for hvem som kan endre status.

## Konsekvenser
- Nettsiden kan filtrere på status, men skiller ikke publisert fra upublisert.
- Når arbeidsflyten bestemmes, skrives en ny ADR. Mulige grep er da CODEOWNERS, statusregler i kryssjekk og at
  bare visse statuser publiseres.
