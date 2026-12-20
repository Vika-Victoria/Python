export function shuffle(cards, random = Math.random) {
  const copy = [...cards];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}
export class Reading {
  constructor() { this.reset(); }
  reset() { this.phase = 'idle'; this.positions = []; this.deck = []; this.selected = []; }
  configure(positions) {
    if (!positions.length) throw new Error('Потрібні позиції.');
    this.reset(); this.positions = [...positions]; this.phase = 'configured';
  }
  prepare(cards, random = Math.random) {
    if (!['configured','ready'].includes(this.phase)) return false;
    if (new Set(cards.map(card => card.id)).size !== cards.length || cards.length < this.positions.length) return false;
    this.deck = shuffle(cards,random); this.phase = 'ready'; return true;
  }
  start() { if (this.phase !== 'ready') return false; this.phase = 'selecting'; return true; }
  select(index, random = Math.random) {
    if (this.phase !== 'selecting' || !Number.isInteger(index) || !this.deck[index]) return false;
    const card = this.deck[index];
    if (this.selected.some(entry => entry.card.id === card.id)) return false;
    this.selected.push({card, position:this.positions[this.selected.length], orientation:random() < .5 ? 'upright' : 'reversed'});
    if (this.selected.length === this.positions.length) this.phase = 'completed';
    return true;
  }
}
