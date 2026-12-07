# klant-template

Template-repository voor de workshop. Elke deelnemer maakt hiermee een repo voor een eigen klant en rol,
en werkt daarin met GitHub Copilot: custom agents, skills en de coding agent.

- Alles wat klantspecifiek is, staat alleen in `AGENTS.md`.
- `.github/agents/` en `.github/skills/` bevatten geen klantnamen, zodat ze later naar een gedeelde bibliotheek kunnen.
- Elke plek die je moet invullen, is gemarkeerd met `TODO(vul in): <wat>`. Je vindt ze met `grep -rn "TODO(vul in)" .`
- Python 3.12 (vastgezet in `.python-version`), alleen de standaardbibliotheek. pytest is de enige dev-dependency.
- [uv](https://docs.astral.sh/uv/) beheert Python, de virtualenv en de dependencies. Lokaal, in CI en voor de Copilot coding agent.
- Het werkt meteen: `uv run pytest tests/unit tests/integration` slaagt op een verse clone. Placeholder-tests worden overgeslagen, ze falen niet.

De stappen voor deelnemers staan in [OEFENING.md](OEFENING.md).

## Wat heb je nodig

- **[uv](https://docs.astral.sh/uv/getting-started/installation/).** Installeer met `brew install uv` (macOS) of `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"` (Windows).
  Python hoef je niet apart te installeren: uv haalt zelf de versie uit `.python-version` op. De standaard `python3` op macOS (vaak 3.9) maakt dus niet uit.
- **[GitHub CLI](https://cli.github.com/)**, ingelogd met `gh auth login`.
- **GitHub Copilot** in VS Code, voor de custom agents en skills in `.github/`.
- **Copilot coding agent**, voor stap 7 van de oefening (issue toewijzen aan Copilot). Dat vraagt een Copilot-abonnement waarin de coding agent zit. In een organisatie moet een beheerder hem ook aanzetten.

## Snel proberen

Zonder iets in te vullen kun je de repo klonen en de tests draaien:

```bash
gh repo clone LaurentBijman/klant-template
cd klant-template
uv sync                                      # maakt .venv met Python 3.12 en installeert pytest
uv run pytest tests/unit tests/integration   # verwacht: 1 passed, 2 skipped
```

`uv run` draait een commando in `.venv`, zonder dat je die eerst hoeft te activeren.

Open de map daarna in VS Code en kies in Copilot Chat de agent `data-engineer` om te zien hoe een ingevulde agent werkt.
Wil je de hele oefening doen, maak dan een eigen kopie zoals in [OEFENING.md](OEFENING.md) staat, en werk niet in deze template zelf.

## Inhoud

```
klant-template/
├── AGENTS.md                         klantcontext: bronnen, omgevingen, testen, regels (de enige klantlaag)
├── OEFENING.md                       stappenplan voor deelnemers
├── README.md                         dit bestand
├── .gitignore                        houdt .venv, caches en .env buiten git
├── .python-version                   Python-versie (3.12) die uv gebruikt
├── pyproject.toml                    projectnaam, Python >=3.12, pytest in de dev-groep en pytest-config
├── uv.lock                           exacte versies van alle dependencies, door uv beheerd (niet met de hand aanpassen)
├── .github/
│   ├── agents/
│   │   ├── data-engineer.agent.md    ingevulde voorbeeld-agent
│   │   └── jouw-rol.agent.md         agent voor jouw rol, nog in te vullen
│   ├── skills/
│   │   ├── nieuwe-pipeline/
│   │   │   ├── SKILL.md              ingevulde voorbeeld-skill: nieuwe ingest-pipeline
│   │   │   └── template.py           sjabloon: laden(), valideren(), schrijven()
│   │   └── jouw-taak/
│   │       └── SKILL.md              skill voor jouw terugkerende taak, nog in te vullen
│   ├── hooks/tests.json              Copilot-hook: draait uv run pytest tests/unit -q na elke toolstap van de agent
│   ├── workflows/
│   │   ├── tests.yml                 CI: job "tests" op pull_request en push naar main
│   │   └── copilot-setup-steps.yml   installeert uv en dependencies voor de Copilot coding agent
│   └── ISSUE_TEMPLATE/taak.md        issue-template met acceptatiecriteria en testgevallen
├── pipelines/
│   ├── __init__.py                   maakt pipelines een package
│   └── jouw_bron.py                  kopie van template.py voor jouw bron, nog in te vullen
└── tests/
    ├── unit/test_jouw_bron.py        import-test en een overgeslagen voorbeeldtest
    └── integration/test_contract_jouw_bron.py   overgeslagen schema-contracttest
```

## Testen

```bash
uv run pytest tests/unit tests/integration
```

Een dependency toevoegen doe je met uv, niet met pip, zodat `pyproject.toml` en `uv.lock` samen bijgewerkt worden:

```bash
uv add <pakket>          # dependency van de pipelines zelf
uv add --dev <pakket>    # alleen voor ontwikkelen en testen, zoals pytest
```

Commit `pyproject.toml` en `uv.lock` altijd samen. CI draait `uv sync --locked` en faalt als die twee niet bij elkaar passen.

## Template-repository

Deze repo staat op [LaurentBijman/klant-template](https://github.com/LaurentBijman/klant-template) en is als
**Template repository** ingesteld (**Settings → General**). Deelnemers maken een kopie met:

```bash
gh repo create <account-of-org>/<klant> --template LaurentBijman/klant-template --private --clone
```

Labels zoals `type:feature` uit de issue-template worden niet meegekopieerd. Maak ze in je kopie aan met
`gh label create type:feature`, anders laat GitHub het label weg.

## Rulesets (staan in GitHub, niet in bestanden)

Deze regels gelden voor de `main`-branch van de klantrepo's en worden niet gekopieerd met de template.
Staan de klantrepo's in een organisatie, stel ze dan één keer in onder **Organization settings → Rules → Rulesets**.
Staat je kopie op je eigen account, stel ze dan per repo in onder **Settings → Rules → Rulesets**.

- **Required status check `tests`**: de job uit `.github/workflows/tests.yml` moet groen zijn voor een merge.
- **Review door een tweede collega op PR's van agents**: een PR die een agent heeft gemaakt, merget pas na goedkeuring door een andere collega dan degene die de agent aanstuurde.
- **Dezelfde regels voor PR's van de Copilot cloud agent**: geen bypass voor de Copilot coding agent. Ook zijn PR's hebben de check `tests` en een review van een tweede collega nodig.

## Copilot-hook

`.github/hooks/tests.json` draait `uv run pytest tests/unit -q` na elke toolstap van de Copilot-agent
(event `postToolUse`, `type: "command"` met `bash`/`powershell`, `cwd` en `timeoutSec`). Getest in Copilot:

- Copilot leest de hook uit `.github/hooks/*.json`.
- De hook draait na elke toolstap van de agent.
- De uitvoer van de hook gaat terug naar de agent. Faalt een test, dan ziet de agent dat en lost hij het zelf op.

Houd de hook snel: hij draait na elke stap. Daarom staan alleen de unit-tests erin; de integratietests draaien in CI.
De regel "Klaar = unit en integratie groen" in `AGENTS.md` blijft gelden.

De hook gebruikt `uv run`, dus uv moet beschikbaar zijn waar de agent draait. Lokaal installeer je uv zelf (zie
[Wat heb je nodig](#wat-heb-je-nodig)). Voor de Copilot coding agent in de cloud doet `.github/workflows/copilot-setup-steps.yml` dat.
