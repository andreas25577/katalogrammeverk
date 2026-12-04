# Smudi

`smudi.css` og filene i `assets/` er hentet fra npm-pakken
[`@smudi/designsystem`](https://www.npmjs.com/package/@smudi/designsystem) versjon 2.3.0,
publisert av UDI under MIT-lisens. Dokumentasjon: <https://smudi.udi.no/>.

Smudi bygger på [Designsystemet](https://designsystemet.no/) fra Digdir.
Fontene Inter og JetBrains Mono er under SIL Open Font License (se `assets/JetBrainsMono-OFL.txt`).

Oppdatere til ny versjon:

```bash
npm pack @smudi/designsystem
tar xzf smudi-designsystem-*.tgz
cp package/@smudi/styles.css nettside/tema/smudi/smudi.css
cp package/@smudi/assets/*.woff2 nettside/tema/smudi/assets/
```

Kjør `make vis` og se over sidene etterpå.
