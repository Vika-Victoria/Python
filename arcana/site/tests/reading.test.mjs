import test from 'node:test';
import assert from 'node:assert/strict';
import {Reading,shuffle} from '../assets/js/tarot-engine.mjs';
const cards = [{id:'a'},{id:'b'},{id:'c'}];
test('shuffle preserves input and cards', () => {
  const original = [...cards];
  const result = shuffle(cards,() => 0);
  assert.deepEqual(cards,original);
  assert.equal(new Set(result).size,3);
});
test('reading enforces phases and unique cards', () => {
  const reading = new Reading();
  assert.equal(reading.start(),false);
  reading.configure(['Минуле','Теперішнє']);
  assert.equal(reading.prepare(cards,() => 0),true);
  assert.equal(reading.start(),true);
  assert.equal(reading.select(0,() => .2),true);
  assert.equal(reading.select(0),false);
  assert.equal(reading.select(1,() => .8),true);
  assert.equal(reading.phase,'completed');
  assert.equal(reading.selected[0].orientation,'upright');
  assert.equal(reading.selected[1].orientation,'reversed');
  assert.equal(reading.select(2),false);
  reading.reset();
  assert.equal(reading.phase,'idle');
  assert.deepEqual(reading.selected,[]);
});
test('rejects insufficient and duplicate cards', () => {
  const reading = new Reading();
  reading.configure(['a','b']);
  assert.equal(reading.prepare([cards[0]]),false);
  assert.equal(reading.prepare([cards[0],cards[0]]),false);
});
