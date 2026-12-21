import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';
const {parseArmyJSON} = await import(pathToFileURL(resolve(process.argv[2])));
const rows = parseArmyJSON(JSON.parse(readFileSync(process.argv[3],'utf8')));
assert.deepEqual(rows.map(r=>[r.name,r.points,r.kind,r.import_parent]),[
 ['Company Command Squad',60,'Non-vehicle',''],
 ['Centaur',41,'Vehicle','Company Command Squad']
]);
assert(rows.every(r=>r.game==='Warhammer 40K 5th Edition'));
assert(rows[0].stats.includes('Company Commander'));
assert(!rows[0].stats.includes('Centaur'));
assert(rows[1].stats.includes('Centaur'));
console.log('Muster parser fixture passed, 60 + 41 points on two cards.');
