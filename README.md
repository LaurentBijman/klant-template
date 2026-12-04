# klant-template

Template-repository voor de workshop. Elke deelnemer maakt hiermee een repo voor een eigen klant en rol,
en werkt daarin met GitHub Copilot: custom agents, skills en de coding agent.

- Alles wat klantspecifiek is, staat alleen in `AGENTS.md`.
- `.github/agents/` en `.github/skills/` bevatten geen klantnamen, zodat ze later naar een gedeelde bibliotheek kunnen.
- Elke plek die je moet invullen, is gemarkeerd met `TODO(vul in): <wat>`. Je vindt ze met `grep -rn "TODO(vul in)" .`
- Python 3.12, alleen de standaardbibliotheek. pytest is de enige dev-dependency.
- Het werkt meteen: `pytest tests/unit tests/integration` slaagt op een verse clone. Placeholder-tests worden overgeslagen, ze falen niet.

De stappen voor deelnemers staan in [OEFENING.md](OEFENING.md).

## Inhoud

```
klant-template/
├── AGENTS.md                         klantcontext: bronnen, omgevingen, testen, regels (de enige klantlaag)
├── OEFENING.md                       stappenplan voor deelnemers
├── README.md                         dit bestand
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

```bash
python -m pip install pytest
pytest tests/unit tests/integration
```

## Als template-repository instellen

1. Push deze repo naar `onze-org/klant-template`.
2. Ga naar **Settings → General** en zet **Template repository** aan.
3. Deelnemers maken een kopie met:
   `gh repo create onze-org/<klant> --template onze-org/klant-template --private --clone`

## Ruleset van de organisatie (staat in GitHub, niet in bestanden)

Deze regels stel je in onder **Organization settings → Rules → Rulesets** en ze gelden voor de `main`-branch
van alle klantrepo's. Ze worden niet gekopieerd met de template.

- **Required status check `tests`**: de job uit `.github/workflows/tests.yml` moet groen zijn voor een merge.
- **Review door een tweede collega op PR's van agents**: een PR die een agent heeft gemaakt, merget pas na goedkeuring door een andere collega dan degene die de agent aanstuurde.
- **Dezelfde regels voor PR's van de Copilot cloud agent**: geen bypass voor de Copilot coding agent. Ook zijn PR's hebben de check `tests` en een review van een tweede collega nodig.

## Controleren tegen de Copilot-docs

`.github/hooks/tests.json` volgt het hooks-formaat zoals wij het kennen (`version: 1`, event `postToolUse`,
`type: "command"` met `bash`/`powershell`, `cwd` en `timeoutSec`). Dit is niet geverifieerd: **controleren tegen de Copilot-docs**. Let vooral op:

- of `.github/hooks/*.json` de juiste plek is voor jouw Copilot-omgeving (coding agent, CLI, VS Code);
- of `postToolUse` alleen na bewerkingen kan vuren. Zonder filter draait de hook na elke toolstap, niet alleen na een bewerking;
- of de uitvoer van de hook terug naar de agent gaat, zodat die falende tests zelf kan oplossen. Zo niet, dan blijft de regel "Klaar = pytest groen" in de agent en skill het vangnet.
