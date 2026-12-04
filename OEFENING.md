# Oefening

Je maakt van deze template een repo voor je eigen klant en rol, en laat GitHub Copilot er een echte taak in uitvoeren.

1. Kopieer de repo:
   ```bash
   gh repo create onze-org/<klant> --template onze-org/klant-template --private --clone
   ```
2. Vul AGENTS.md in: klant, bronnen, omgevingen.
3. Kies je rol-agent in `.github/agents/`, of hernoem en vul `jouw-rol.agent.md` in.
4. Schrijf één skill voor iets dat je vaak doet: hernoem `.github/skills/jouw-taak/` en vul `SKILL.md` in.
5. Hernoem `pipelines/jouw_bron.py` en de twee testbestanden naar je eigen bron:
   - `tests/unit/test_jouw_bron.py` → `tests/unit/test_<bron>.py`
   - `tests/integration/test_contract_jouw_bron.py` → `tests/integration/test_contract_<bron>.py`
6. Maak met het template **Taak** een issue voor één echte taak.
7. Wijs het issue toe aan Copilot en keur het plan goed: eerst tests, dan code.
8. Lees de PR en vergelijk je skills met die van je buur.

Alle plekken die je nog moet invullen vind je met:

```bash
grep -rn "TODO(vul in)" .
```
