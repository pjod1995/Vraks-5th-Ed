# Siege of Vraks branch audit

**Playable branch build for testing. Release verification is incomplete. Keep main unchanged pending approval.**

## Install the branch in New Recruit

1. Save any local edits and export rosters you need to retain. This branch keeps the original system ID and changes the display name to Warhammer 40,000 5th Edition for Campaign Muster detection. Use a separate browser profile for testing if main is already installed.
2. Sign into GitHub and [download the vraks-expansion ZIP](https://github.com/pjod1995/Vraks-5th-Ed/archive/refs/heads/vraks-expansion.zip). Extract it. A repository URL without a branch may install the default branch.
3. Open [New Recruit](https://www.newrecruit.eu/) and open MySystems. Use the local upload option. Select the extracted directory on desktop, or select the .gst and **all** .cat files together. Keep filenames intact. See [the data tutorial](https://www.newrecruit.eu/tutorials/data).
4. Create a fresh list using Warhammer 40,000 5th Edition and Default Force. Pick the indicated Vraks catalogue. In Configuration select the Krieg army list, Renegades and Heretics army list or Vraks warband as appropriate. Use one list per force. Select a different list only after clearing prior purchases.
5. Check the sample totals below. Export roster JSON from New Recruit and load the file into Campaign Muster. Verify vehicle and command squad cards separately. Refresh local data by repeating the branch download and import when the branch changes.

## Source and implementation map

Page numbers are printed pages, not scan indices. Only the original IA5–7 scans were used from Downloads. The later collected Siege of Vraks edition is excluded.

| Catalogue | Source | Scope |
|---|---|---|
| Imperial Guard – Death Korps of Krieg | IA5 pp130–144, IA6 pp95,99, IA7 pp125–136 | Siege Regiment (18 choices) or Armoured Battlegroup (19). Siege uses the [fifth-edition replacement](https://www.scribd.com/document/552779931/kreig) pp131–143 and [12 August 2010 FAQ](https://www.yumpu.com/en/document/view/42937125/death-korps-of-krieg-update-faq-forge-world). |
| Imperial Guard – Vraksian Militia | IA5 pp156–167, IA6 pp134–145, IA7 pp175–188 | 27 choices each for Defenders, Slaughter and Decay. The base list uses the supplied IA5_RH.pdf pp156–167 and IA5_RHFAQ.pdf (2 August 2010). The cult lists retain their own prices and transports. |
| Space Marines | IA5 pp145–154, IA6 pp123–132, IA7 pp98–124 | Dark Angels, Angels of Absolution, Red Hunters, Red Scorpions and Grey Knights. Filtered parent units, local transport variants, Tactical Squad, both Dreadnoughts and Hector Rex. |
| Chaos Space Marines – Vraks | IA7 pp138–143,153,156,172,174 | Eleven warband identities, parent codex units, Necrosius, Zhufor with Skulltakers retinue, Blight Drones and Blood Slaughterers. Warband identity does not confer an invented faction bonus. |

### Defenders of Vraks update

- FAQ Q1–7 covers combined infantry and shared Leadership, Workers (20–40, Ld6), WS4 Champion, both carapace options and up to four company Veterans. A 30-point command with four Veterans and carapace costs 59 points, or 74 with the Exalted upgrade.
- Q8–14 covers Psyker timing and attachments, excluded siege weapons, individual Ogryn rolls, movement-triggered minefields and fixed strike locations. The minefield replacement supersedes printed p167. Q17 directs players to the fifth-edition transport codices.
- Q15–16 keeps standard lists separate. Apocalypse list mixing, super-heavy awareness and per-1,000-point limits remain table agreements or manual checks. These PDFs give no new super-heavy profiles or prices.
- [ ] Live-test the two crew limits, four Veteran replacements, fire points and list switching in New Recruit. Check individual weapon allocations and transport eligibility when combining squads. The offline Campaign Muster fixture covers the existing Krieg example only.

The published replacement Siege list supersedes the original IA5 prices and Engineer upgrades. In particular the Engineer gas upgrade is 20 points for the squad. FAQ corrections include combining heavy squads, mandatory uniform weapons, free Watchmaster lasgun, no force slot for drills, blocked tunnels, towing, Centaur weapon protection, Cyclops detonation and artillery netting. The separate Armoured list retains its own values. Slot-free advisors and drills appear under Configuration. The game system supplies standard HQ 1–2, Troops 2–6, and 0–3 each for Elites, Fast Attack and Heavy Support.

## Reproducible checks

From the repository root run the following with Python 3.10 or later. The optional second step uses the standalone Campaign Muster importer and Node.js. Keep the generated fixture outside the repository.

```powershell
python tests/verify_vraks.py --fixture ../vraks-sample.json
node tests/muster.mjs <path-to-roster-import.mjs> ../vraks-sample.json
```

- XML parse of all catalogues and system, ID collision checks on changed elements, link and type resolution, profile characteristic membership, default selections, publication targets, and Guard selector coverage passed in the offline checks.
- The fixture is a generated selection tree. The local Campaign Muster importer returned one 60-point command squad and a separate 41-point Centaur including searchlight, both identified as fifth edition. No actual New Recruit JSON was used in this test.
- Check a 180-point Siege force with one bare Company Command Squad and two five-model Engineer squads. An Infantry Platoon starts at 160. With six line and three mortar squads it is 595 before upgrades. Reject one or seven line squads. A Hades requires an Engineer squad and must not satisfy the compulsory two Troops.
- Armoured test with a company tank, squadron command and two single-tank Troops purchases totals 610. Remove the squadron command and confirm an error.
- Minimum basic militia platoons cost 130 / 160 / 160 for Defenders / Slaughter / Decay. Company squads cost 30 / 40 / 30. Check that switching lists cannot retain a legal selection from a different library.
- Red Scorpions start at 90 for five, 170 for ten and 195 for ten with Apothecary. With plasma gun and lascannon the last case costs 215. Siege and Chaplain Dreadnoughts cost 120 and 175. Confirm the Drop Pod and squad weapons require ten. Test both Chaos engine prerequisites and the unique character limits.

## Outstanding verification and omissions

- [ ] IA7 p132 has a blank Infantry Squad cost. This Armoured Troops entry is withheld. Locate a dated erratum. Verify whether p125 limits tank models or squadron selections per command tank. This build limits Troops squadron selections. The Gorgon is available only where the list explicitly offers it.
- [ ] Obtain the applicable IA1/IA3 and Imperial Armour Apocalypse II references. Hydra and Medusa static platforms are omitted. Trojan options lack full vehicle sheets. Reconcile cross-list vehicle costs, especially the IA6 references, with the correct fifth-edition updates. Militia vehicles currently use single-model IG data and matching Vraks vehicle variants. IA6 p144 shows conflicting strike header and table prices, so the individual table values are used.
- [ ] Complete the independent fifth-edition FAQ and codex comparison, including Dark Angels equipment, Marine retinues, the original IA7 Daemonhunters rules for Hector Rex versus the later fifth-edition Grey Knights codex, and his henchman profiles. Chapter and warband eligibility, parent unlocks and some nested upgrades need a full review. Do not use the sixth-edition character downloads. Confirm any fifth-edition rules for additional named participants before adding campaign-only identities as purchasable characters.
- [ ] Some options still give a name or abbreviated reminder rather than a full profile, particularly aircraft payloads, vehicle upgrades, psychic powers, ammunition and army rules. Check all linked and printed profiles, page references and replacements independently. Some upgrades charge at squad level and require manual assignment. Test simultaneous weapon, banner, vox and heavy-team allocation, compulsory gear replacement, advisors, mixed-model pricing, transport limits and uniform squadron upgrades.
- [ ] Separate Apocalypse detachments, daemon-only profiles, scenario formations and campaign objectives have not been implemented in these standard force lists. Do not treat them as ordinary force choices.
- [ ] Run live New Recruit import, legal and illegal roster validation, full JSON export and Campaign Muster round-trip tests. Confirm default quantities, duplicate suppression, parent conditions, platoon cards and included-cost transports. The offline script does not execute New Recruit modifiers or validate against an XSD.
- [ ] The inherited data has 316 repeated identifier values outside changed catalogue elements. Review before release. Custodes, Mechanicus, Leagues of Votann and Genestealer Cult are still present as separate inherited catalogues. No unrelated faction was deleted. Audit shared parent content for additional later-edition items.
- [ ] Review the branch diff and obtain approval before merging.
