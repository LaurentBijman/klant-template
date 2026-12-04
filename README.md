# klant-template

Template-repository voor de workshop. Elke deelnemer maakt hiermee een repo voor een eigen klant en rol,
en werkt daarin met GitHub Copilot: custom agents, skills en de coding agent.

- Alles wat klantspecifiek is, staat alleen in `AGENTS.md`.
- `.github/agents/` en `.github/skills/` bevatten geen klantnamen, zodat ze later naar een gedeelde bibliotheek kunnen.
- Elke plek die je moet invullen, is gemarkeerd met `TODO(vul in): <wat>`. Je vindt ze met `grep -rn "TODO(vul in)" .`
- Python 3.12, alleen de standaardbibliotheek. pytest is de enige dev-dependency.
- Het werkt meteen: `pytest tests/unit tests/integration` slaagt op een verse clone. Placeholder-tests worden overgeslagen, ze falen niet.

De stappen voor deelnemers staan in [OEFENING.md](OEFENING.md).

## Wat heb je nodig

- **Python 3.12 of nieuwer.** Op macOS is de standaard `python3` vaak 3.9; installeer 3.12 met `brew install python@3.12` of `uv python install 3.12`.
- **[GitHub CLI](https://cli.github.com/)**, ingelogd met `gh auth login`.
- **GitHub Copilot** in VS Code, voor de custom agents en skills in `.github/`.
- **Copilot coding agent**, voor stap 7 van de oefening (issue toewijzen aan Copilot). Dat vraagt een Copilot-abonnement waarin de coding agent zit. In een organisatie moet een beheerder hem ook aanzetten.

## Snel proberen

Zonder iets in te vullen kun je de repo klonen en de tests draaien:

```bash
gh repo clone LaurentBijman/klant-template
cd klant-template
python3.12 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install pytest
pytest tests/unit tests/integration   # verwacht: 1 passed, 2 skipped
```

Open de map daarna in VS Code en kies in Copilot Chat de agent `data-engineer` om te zien hoe een ingevulde agent werkt.
Wil je de hele oefening doen, maak dan een eigen kopie zoals in [OEFENING.md](OEFENING.md) staat, en werk niet in deze template zelf.

## Inhoud

```
klant-template/
├── AGENTS.md                         klantcontext: bronnen, omgevingen, testen, regels (de enige klantlaag)
├── OEFENING.md                       stappenplan voor deelnemers
├── README.md                         dit bestand
├── .gitignore                        houdt .venv, caches en .env buiten git
├── pyproject.toml                    projectnaam, Python >=3.12, pytest als dev-dependency en pytest-config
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
│   ├── hooks/tests.json              Copilot-hook: draait pytest tests/unit -q na elke toolstap van de agent
│   ├── workflows/tests.yml           CI: job "tests" op pull_request en push naar main
│   └── ISSUE_TEMPLATE/taak.md        issue-template met acceptatiecriteria en testgevallen
├── pipelines/
│   ├── __init__.py                   maakt pipelines een package
│   └── jouw_bron.py                  kopie van template.py voor jouw bron, nog in te vullen
└── tests/
    ├── unit/test_jouw_bron.py        import-test en een overgeslagen voorbeeldtest
    └── integration/test_contract_jouw_bron.py   overgeslagen schema-contracttest
```

## Testen

Met de virtualenv uit [Snel proberen](#snel-proberen) actief:

```bash
pytest tests/unit tests/integration
```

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

## Controleren tegen de Copilot-docs

`.github/hooks/tests.json` volgt het hooks-formaat zoals wij het kennen (`version: 1`, event `postToolUse`,
`type: "command"` met `bash`/`powershell`, `cwd` en `timeoutSec`). Dit is niet geverifieerd: **controleren tegen de Copilot-docs**. Let vooral op:

- of `.github/hooks/*.json` de juiste plek is voor jouw Copilot-omgeving (coding agent, CLI, VS Code);
- of `postToolUse` alleen na bewerkingen kan vuren. Zonder filter draait de hook na elke toolstap, niet alleen na een bewerking;
- of de uitvoer van de hook terug naar de agent gaat, zodat die falende tests zelf kan oplossen. Zo niet, dan blijft de regel "Klaar = pytest groen" in de agent en skill het vangnet.
