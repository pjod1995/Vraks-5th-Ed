# Vraks expansion release audit

Status: NOT PLAYABLE / incomplete. Do not merge until all gates pass.
Rules cutoff: end of Warhammer 40,000 fifth edition. Original IA 5, 6, 7 plus applicable pre-sixth-edition errata and replacement lists. Exclude second-edition Vraks and post-fifth-edition sources.

## Implementation
- [ ] Inventory each printed army list by HQ, Elites, Troops, Fast Attack, Heavy Support and transports.
- [ ] Record source volume, printed page, applicable update and supersession status per entry.
- [ ] Implement all models, profiles, costs, default gear, upgrades, rules, transports and constraints.
- [ ] Verify Red Scorpions and additional Imperial/Chaos units against source eligibility.
- [ ] Keep Apocalypse-only units separate from normal force organisation.
- [ ] Promote each staging library to a playable catalogue only when complete.

## Audit
- [ ] Check army-list eligibility and later fifth-edition replacements.
- [ ] Check all base costs, per-model costs, squad sizes, mandatory selections, mutually exclusive options and unique characters.
- [ ] Check weapon profiles, armour saves, vehicle facings, transport capacity, special rules and army-wide rules.
- [ ] Check platoon slot counting, advisors, dedicated transports and conditional force organisation.
- [ ] Check all XML IDs, references, publication IDs, profile types, cost types, catalogue links and revision numbers.
- [ ] Audit existing Red Scorpions rules and character upgrades.
- [ ] Audit existing repository for anachronistic factions (including Custodes, Mechanicus, Votann and Genestealer Cult) without deleting them without approval.
- [ ] Test minimum and maximum legal rosters and intentionally illegal rosters.
- [ ] Test New Recruit import and JSON export, including Campaign Muster unit separation.
- [ ] Review branch diff and obtain approval before merging.

## Deployment
1. Open GitHub branch vraks-expansion and inspect the diff against main.
2. Finish and validate all WIP libraries before exposing them as playable catalogues.
3. Use the New Recruit editor repository connection with the expansion branch, if supported; otherwise download the branch ZIP and import into a separate local test game system.
4. Test each faction, points and validation; export sample JSON.
5. Open a pull request into main only after audit gates pass.
6. Merge, refresh New Recruit data, and verify a new roster in each faction.
