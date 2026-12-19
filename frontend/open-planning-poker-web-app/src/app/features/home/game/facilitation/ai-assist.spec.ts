import { looksTooBig } from './ai-helpers';

describe('looksTooBig', () => {
  const deck = ['0', '0.5', '1', '2', '3', '5', '8', '13', '❓', '⏸️'];

  it('is true when someone played the highest card', () => {
    expect(looksTooBig(['5', '13', '8'], deck)).toBe(true);
  });

  it('is true when a third of the votes are "?"', () => {
    expect(looksTooBig(['❓', '3', '5'], deck)).toBe(true);
  });

  it('is false for an ordinary spread and without votes', () => {
    expect(looksTooBig(['3', '5', '5'], deck)).toBe(false);
    expect(looksTooBig([], deck)).toBe(false);
  });
});
