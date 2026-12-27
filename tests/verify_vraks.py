"""Offline catalogue and points checks. Run with Python 3.10+."""
import collections
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    r = ET.parse(path).getroot()
    for e in r.iter():
        e.tag = e.tag.split('}')[-1]
    return r


system = read(next(ROOT.glob('*.gst')))
cats = {p.stem: read(p) for p in ROOT.glob('*.cat')}
changed = {k:r for k,r in cats.items() if k.startswith((
    'Space Marines - ', 'Death Korps of Krieg - ', 'Imperial Guard - ',
    'Renegades and Heretics - ', 'Chaos Space Marines - '))}
assert len(changed) == 13
ids = collections.Counter(e.get('id') for r in [system, *cats.values()]
                          for e in r.iter() if e.get('id'))
print('Inherited repeated identifiers:', sum(v>1 for v in ids.values()))
for k,r in changed.items():
    assert r.get('gameSystemId') == system.get('id')
    assert r.get('name') == k
    linked = [cats[a.get('name')] for a in r.findall('catalogueLinks/*')]
    known = {e.get('id'):e for f in [system,r,*linked] for e in f.iter() if e.get('id')}
    for e in r.iter():
        if e.get('id'):
            assert ids[e.get('id')] == 1, (k,e.attrib)
            assert len(set(a.tag for a in e)) == len(e), (k,e.attrib)
        if e.tag == 'constraint':
            assert e.get('type') in ('min', 'max'), (k, e.attrib)
            assert e.get('scope'), (k, e.attrib)
        if e.tag == 'condition':
            assert e.get('type') in ('lessThan', 'greaterThan', 'atLeast', 'atMost',
                                     'equalTo', 'notEqualTo', 'instanceOf', 'notInstanceOf'), (k, e.attrib)
        if e.tag in ('condition','repeat'):
            assert e.get('childId') in known or e.get('childId') in ('any','model','unit','upgrade'), (k,e.attrib)
        if e.get('defaultSelectionEntryId'):
            assert e.get('defaultSelectionEntryId') in {x.get('id') for x in e.iter()}, (k,e.attrib)
        for key in ['typeId','publicationId','targetId']:
            if e.get(key):
                assert e.get(key) in known, (k,e.attrib)
        if e.tag == 'entryLink':
            assert known[e.get('targetId')].tag == e.get('type'), (k,e.attrib)
            assert e.get('name') not in ('Impulsor','Gladiator','Repulsor','Venomcrawler','Forgefiend','Maulerfiend')
        if e.tag == 'profile':
            pt = known[e.get('typeId')]
            valid = {a.get('id') for a in pt.findall('characteristicTypes/*')}
            assert all(z.get('typeId') in valid for z in e.findall('characteristics/*')), (k,e.attrib)
        if e.tag == 'cost':
            assert known[e.get('typeId')].tag == 'costType'
    if k.startswith('Imperial Guard -'):
        options = r.findall('sharedSelectionEntries/selectionEntry/selectionEntryGroups/selectionEntryGroup/selectionEntries/*')
        assert len(options) == len(linked)-1
        for option,lib in zip(options,linked[1:]):
            available = {e.get('id') for e in lib.findall('sharedSelectionEntries/*')}
            assert available and all(e.get('page') and e.get('publicationId') for e in lib.findall('sharedSelectionEntries/*'))
            for link in r.findall('entryLinks/*')[1:]:
                conditions = link.findall('modifiers/modifier/conditions/condition')
                assert len(conditions)==2
                assert all((c.get('childId')==option.get('id')) == (link.get('targetId') in available)
                           for c in conditions)
                assert all(c.get('type')=='lessThan' and c.get('value')=='1' for c in conditions)
                assert {m.get('value') for m in link.findall('modifiers/*')} == {'true','0'}
            print(option.get('name'),len(available),'purchases')

def item(r,n):
    return next(e for e in r.iter() if e.tag in ('selectionEntry','selectionEntryGroup') and e.get('name')==n)


def amount(e):
    return sum(int(float(c.get('value'))) for c in e.findall('costs/*'))


def check_size(e,lo,hi):
    def valid(n):
        return all((n>=int(c.get('value')) if c.get('type')=='min' else n<=int(c.get('value')))
                   for c in e.findall('constraints/*'))
    assert valid(lo) and valid(hi) and not valid(lo-1) and not valid(hi+1), e.attrib


def bill(r,*items):
    return sum(amount(item(r,n))*count for n,count in items)


siege = cats['Death Korps of Krieg - Siege Regiment']
army = cats['Death Korps of Krieg - Armoured Battlegroup']
red = cats['Space Marines - Red Scorpions']
csm = cats['Chaos Space Marines - Vraks']
sq = item(red,'Red Scorpion Tactical Squad')
check_size(item(sq,'Squad'),5,10)
assert amount(sq)+bill(sq,('Space Marine',4))==90
assert amount(sq)+bill(sq,('Space Marine',7),('Marine Gunner',1),('Marine Heavy Gunner',1),
                       ('Red Scorpions Apothecary',1),('Plasma Gun',1),('Lascannon',1))==215
assert amount(item(red,'Siege Dreadnought'))==120
assert amount(item(red,'Chaplain Dreadnought'))==175
platoon = item(siege,'Infantry Platoon')
check_size(item(platoon,'Infantry Squad'),2,6)
assert bill(platoon,('Platoon Command Squad',1),('Infantry Squad',2))==160
assert bill(platoon,('Platoon Command Squad',1),('Infantry Squad',6),('Heavy Weapons Squad',3))==595
engineers = item(siege,'Krieg Engineer Squad')
assert amount(engineers)+bill(engineers,('Engineer',9),('Gas grenades',1),('Mole Launcher',1))==135
assert amount(item(siege,'Company Command Squad'))+2*(amount(engineers)+bill(engineers,('Engineer',4)))==180
assert bill(army,('Company Command Tank',1)) + amount(item(item(army,'Company Command Tank'),'Leman Russ'))==160
assert amount(item(item(army,'Squadron Command Tank'),'Leman Russ'))+2*amount(item(item(army,'Tank Squadron'),'Leman Russ'))+160==610
check_size(item(item(army,'Tank Squadron'),'Leman Russ'),1,3)
assert amount(item(csm,'Zhufor the Impaler'))==185
assert amount(item(csm,'Necrosius'))==160
assert len(item(csm,'Vraks warband').findall('selectionEntryGroups/*/selectionEntries/*'))==11
for n,minimum,maximum,hq in [('Vraksian Militia',130,280,30),('Servants of Slaughter',160,340,40),('Servants of Decay',160,340,30)]:
    r=cats['Renegades and Heretics - '+n]
    p=item(r,'Renegade Militia Platoon')
    check_size(item(p,'Militia Squad'),2,5)
    assert amount(item(r,'Company Command Squad'))==hq
    for count,total in [(2,minimum),(5,maximum)]:
        assert bill(p,('Militia Command Squad',1),('Militia Squad',count))==total
# IA5_RH pp158-167 and IA5_RHFAQ (2 August 2010).
defenders = cats['Renegades and Heretics - Vraksian Militia']
command = item(defenders, 'Company Command Squad')
check_size(item(command, 'Squad members'), 4, 4)
assert item(command, 'Champion').find('.//characteristic[@name="WS"]').text == '4'
for leader, total in [('Champion', 59), ('Exalted Champion', 74)]:
    officer = item(command, leader)
    assert amount(command) + amount(officer) + amount(item(officer, 'Carapace armour')) + 4 * amount(item(command, 'Veteran')) == total
assert item(command, 'Veteran').find('constraints/constraint[@type="max"]').get('value') == '4'
workers = item(defenders, 'Worker')
check_size(workers, 20, 40)
assert workers.find('.//characteristic[@name="Ld"]').text == '6'
assert amount(workers) * 40 == 160
assert not item(defenders, 'Militia Squad').findall('.//selectionEntry[@name="Plasma Pistol"]')
assert amount(item(item(defenders, 'Renegade Armoured Fist Squad'), 'Plasma Pistol')) == 10
psyker = item(defenders, 'Rogue Psyker')
assert amount(psyker.find('selectionEntries/selectionEntry')) + amount(item(psyker, 'Power Weapon')) == 25
disciples = item(defenders, 'Disciples of Xaphan')
assert bill(disciples, ('Champion', 1), ('Disciple', 4), ('Chimera', 1)) + amount(item(item(disciples, 'Chimera'), 'Autocannon')) == 100
for squad, count in [(disciples, 2), (command, 3)]:
    group = item(squad, 'Heavy weapons team')
    assert len(group.findall('modifiers/modifier/conditions/condition')) == count
for transport in defenders.findall('.//profile[@typeName="Transport"]'):
    if transport.get('name') in ('Chimera', 'Rhino'):
        assert 'hatch' in transport.find('characteristics/characteristic[@name="Fire Points"]').text
mine = item(defenders, 'Minefield')
assert amount(mine) == 50 and 'dangerous terrain' in mine.find('rules/rule/description').text
assert not any(e.get('name') in ('Quad Launcher', 'Heavy Mortar', 'Bloodgor Beastman Attack Squad', 'Mutant Rabble')
               for e in defenders.iter('selectionEntry'))
print('XML, Vraks identifiers, references, list gates and selected cost/size checks passed.')

# Build a small selection tree from the real catalogue for the external importer.
def export(e,*children):
    profiles=[dict(name=p.get('name'),typeName=p.get('typeName'),
                   characteristics=[dict(name=z.get('name'),value=z.text) for z in p.findall('characteristics/*')])
              for p in e.findall('profiles/*')]
    return dict(name=e.get('name'),type=e.get('type'),number=1,profiles=profiles,
                costs=[dict(name='Points',value=amount(e))],selections=list(children))


if '--fixture' in sys.argv:
    command=item(siege,'Company Command Squad')
    transport=item(command,'Centaur')
    squad=export(command,export(item(command,'Company Commander')),
                 *[export(item(command,'Veteran Guardsman')) for _ in range(4)],
                 export(transport,export(item(transport,'Searchlight'))))
    data=dict(roster=dict(gameSystemName=system.get('name'),forces=[dict(selections=[squad])]))
    Path(sys.argv[sys.argv.index('--fixture')+1]).write_text(json.dumps(data),encoding='utf8')
