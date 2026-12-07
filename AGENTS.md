# AGENTS.md

> Alles wat klantspecifiek is, staat hier en nergens anders.
> Agents (`.github/agents/`) en skills (`.github/skills/`) blijven klantneutraal,
> zodat we ze later in een gedeelde bibliotheek kunnen zetten.
> Vul elke `TODO(vul in)` in en haal daarna de voorbeelden in commentaar weg.

# TODO(vul in): naam van de klant

Dataplatform op TODO(vul in): platform en belangrijkste tools

<!-- Voorbeeld:
# Gemeente Voorbeeld
Dataplatform op Azure, dbt en Python
-->

## Bronnen

Eén regel per bron: `- <bron> (<type>), <rechten/frequentie>`

- TODO(vul in): bron (type), rechten/frequentie

<!-- Voorbeelden:
- crm (Postgres), alleen lezen
- facturen (sftp), dagelijks om 06:00
-->

## Omgevingen

- TODO(vul in): welke omgevingen er zijn en welke niet

<!-- Voorbeeld:
- dev en prod, geen acc
-->

## Testen

Klaar = unit en integratie groen.

```bash
uv run pytest tests/unit
uv run pytest tests/integration
```

- TODO(vul in): extra testafspraken van deze klant (of haal deze regel weg)

<!-- Voorbeeld:
- Integratietests draaien alleen tegen dev, nooit tegen prod.
-->

## Regels

- Geen secrets in de repo: geen wachtwoorden, tokens of connection strings. Gebruik de secret store van het platform.
- De agent opent een PR en merget nooit zelf.
- TODO(vul in): extra regels van deze klant (of haal deze regel weg)

<!-- Voorbeeld:
- Persoonsgegevens alleen gepseudonimiseerd in dev.
-->
