// The list of pages, in menu order.
// To add a page: create <section>/<page>/ with index.html (copy an existing one)
// and <page>.en.md (plus <page>.fr.md when translated), then add one entry here.
// For another document <name>.en.md in the same folder, the path is '<section>/<page>?page=<name>'.

const SECTIONS = [
  {
    title: { en: 'Players', fr: 'Joueurs' },
    pages: [
      {
        path: 'players/starting-squad',
        title: { en: 'Starting squad', fr: 'Équipe de départ' },
        summary: {
          en: 'How your first 15 players are chosen, their formation, and the money you have left.',
          fr: 'Comment vos 15 premiers joueurs sont choisis, leur formation et l’argent qu’il vous reste.',
        },
      },
      {
        path: 'players/player-types',
        title: { en: 'Player types', fr: 'Types de joueur' },
        summary: {
          en: 'The 12 types, the hidden weights behind them and what players do without the ball.',
          fr: 'Les 12 types, les poids cachés et ce que font les joueurs sans ballon.',
        },
      },
      {
        path: 'players/special-skills',
        title: { en: 'Special skills', fr: 'Compétences spéciales' },
        summary: {
          en: 'The 14 match skills and 6 goal celebrations unlocked by Special Combos, with no slot limit.',
          fr: 'Les 14 compétences de match et 6 célébrations débloquées par les combos spéciaux, sans limite.',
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
  {
    title: { en: 'Season', fr: 'Saison' },
    pages: [
      {
        path: 'season/season-events',
        title: { en: 'Season events', fr: 'Événements de saison' },
        summary: {
          en: 'The full calendar of events, including the StreetPass manager who can join a club in your league.',
          fr: 'Le calendrier complet des événements, dont le manager StreetPass qui peut rejoindre un club de votre ligue.',
        },
      },
      {
        path: 'season/all-star',
        title: { en: 'All Star', fr: 'All Star' },
        summary: {
          en: 'How the 18 players are chosen, position by position, and what a call-up does to potential.',
          fr: 'Comment les 18 joueurs sont choisis, poste par poste, et l’effet d’une convocation sur le potentiel.',
        },
      },
    ],
  },
];
