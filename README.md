# ChorMonitor

Live-Rückmeldung vom Chor an die Technik.

- Chor: https://dionjoschua.github.io/ChorMonitorApp/chor/
- Technik: https://dionjoschua.github.io/ChorMonitorApp/technik/
- Playback (Laptop am Mischpult): https://dionjoschua.github.io/ChorMonitorApp/playback/

Playback: MP3s werden nur im Browser des Laptops gespeichert (IndexedDB), nie hochgeladen. Liedtitel gehen über den Live-Kanal an den Chor.

Ändern: `src/app.html` bearbeiten, dann `python3 src/build.py` ausführen. Das erzeugt `chor/` und `technik/`. Danach committen und pushen.
Live-Verbindung über den öffentlichen MQTT-Broker public.cloud.shiftr.io (kostenlos, ohne Konto, gespeicherte „retained“ Einträge). Raum-Code (BASE) steht in `src/app.html`. ntfy.sh blockiert seit Dez. 2026 das Senden aus Webseiten.
