import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
for (const name of ['tarot-cards','minerals','articles','spreads']) {
  test(name + ' has unique identifiers',async () => {
    const items = JSON.parse(await readFile(new URL('../data/' + name + '.json',import.meta.url),'utf8'));
    assert.ok(items.length);
    assert.equal(new Set(items.map(item => item.id)).size,items.length);
    if (name !== 'spreads') assert.equal(new Set(items.map(item => item.slug)).size,items.length);
  });
}
