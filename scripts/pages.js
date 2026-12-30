// The list of pages, in menu order.
// To add a page: create <section>/<page>/ with index.html (copy an existing one)
// and <page>.en.md (plus <page>.fr.md when translated), then add one entry here.
// For another document <name>.en.md in the same folder, the path is '<section>/<page>?page=<name>'.

const SECTIONS = [
  {
    title: { en: 'Players', fr: 'Joueurs' },
    pages: [
      {
        path: 'players/player-types',
        title: { en: 'Player types', fr: 'Types de joueur' },
        summary: {
          en: 'The 12 types, the hidden weights behind them and what players do without the ball.',
          fr: 'Les 12 types, les poids cachés et ce que font les joueurs sans ballon.',
        },
      },
    ],
  },
  {
    title: { en: 'Match', fr: 'Match' },
    pages: [
      {
        path: 'match/movement-and-tactics',
        title: { en: 'Movement and tactics', fr: 'Déplacements et tactiques' },
        summary: {
          en: 'What decides where a player runs: zones, play style, marking, stats and opponents.',
          fr: 'Ce qui décide des courses d’un joueur : zones, style de jeu, marquage, aptitudes et adversaires.',
        },
      },
    ],
  },
];
