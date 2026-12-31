// Builds every page: header, menus, search, and the Markdown file of the current folder.
(() => {
  const ROOT = new URL('..', document.currentScript.src);
  
  const FOLDER = decodeURI(location.pathname.slice(ROOT.pathname.length))
    .replace(/index\.html$/, '').replace(/\/$/, '');
  
  // A folder shows the document named after it; ?page=<name> picks another one of the same folder.
  const DOCUMENT = new URLSearchParams(location.search).get('page');
  
  const PAGE = FOLDER + (/^[\w-]+$/.test(DOCUMENT ?? '') ? `?page=${DOCUMENT}` : '');
  
  const PAGES = SECTIONS.flatMap((section) => section.pages);

  const TEXT = {
    en: {
      skip: 'Skip to content', search: 'Search the docs', contents: 'Contents', intro: 'Introduction',
      menu: 'Sections', onPage: 'On this page', top: 'Back to top', theme: 'Theme', light: 'Light', dark: 'Dark',
      language: 'Language', level: 'Explanation', simple: 'Simple', detailed: 'Detailed', defence: 'Defence', attack: 'Attack',
      closeTo: 'Close to players', intoSpace: 'Into space', marks: 'Marks an opponent', passes: 'Offers passes',
      guards: 'Guards an area', scores: 'Goes for goal', current: 'Your player is', target: 'To become', train: 'Train',
      sessions: 'Sessions', works: 'Chance', first: 'First', then: 'Then', until: 'until the type is',
      chances: ['Very good', 'Good', 'Uncertain', 'Poor'], noPath: 'No dependable way found.',
      noResult: 'No result.', missing: 'This page could not be loaded.',
      untranslated: 'This page is not translated yet. Here is the English version.',
      region: 'Map of the player types. Each name is written on its area.',
    },
    fr: {
      skip: 'Aller au contenu', search: 'Rechercher', contents: 'Sommaire', intro: 'Introduction',
      menu: 'Rubriques', onPage: 'Sur cette page', top: 'Haut de page', theme: 'Thème', light: 'Clair', dark: 'Sombre',
      language: 'Langue', level: 'Explication', simple: 'Simple', detailed: 'Détaillée', defence: 'Défense', attack: 'Attaque',
      closeTo: 'Près des joueurs', intoSpace: 'Dans l’espace', marks: 'Marque un adversaire', passes: 'Offre des passes',
      guards: 'Garde une zone', scores: 'Va vers le but', current: 'Votre joueur est', target: 'Pour devenir', train: 'Entraînement',
      sessions: 'Séances', works: 'Réussite', first: 'D’abord', then: 'Puis', until: 'jusqu’au type',
      chances: ['Très bonne', 'Bonne', 'Incertaine', 'Faible'], noPath: 'Aucun chemin fiable trouvé.',
      noResult: 'Aucun résultat.', missing: 'Impossible de charger cette page.',
      untranslated: 'Cette page n’est pas encore traduite. Voici la version anglaise.',
      region: 'Carte des types de joueur. Chaque nom est écrit sur sa zone.',
    },
  };

  const lang = readSetting('lang') || (navigator.language.startsWith('fr') ? 'fr' : 'en');
  const t = TEXT[lang] || TEXT.en;
  document.documentElement.lang = lang;
  
  // Readers start with the simple explanation; the choice is remembered.
  const level = readSetting('level') === 'detailed' ? 'detailed' : 'simple';

  // ---------- Small helpers ----------

  function el(tag, attributes = {}, ...children) {
    const node = document.createElement(tag);
    for (const [name, value] of Object.entries(attributes)) {
      if (name.startsWith('on')) node.addEventListener(name.slice(2), value);
      else node.setAttribute(name, value);
    }
    node.append(...children);
    return node;
  }

  function pageUrl(path) {
    const [folder, query] = path.split('?');
    return new URL((folder ? folder + '/' : '') + (query ? '?' + query : ''), ROOT).href;
  }
  const plain = (text) => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  const slug = (text) => plain(text).replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'section';

  // ---------- Markdown ----------

  // players/player-types -> players/player-types/player-types.en.md
  // players/player-types?page=other -> players/player-types/other.en.md
  function markdownUrl(path, code) {
    const [folder, name] = path.split('?page=');
    return new URL(`${name || folder.split('/').pop() || 'home'}.${code}.md`, pageUrl(folder));
  }

  // Text between <!-- detailed --> and <!-- /detailed --> only belongs to the detailed explanation.
  // Markers alone on their line go away with the line, so lists and tables stay in one piece.
  const DETAILED = [
    /^[ \t]*<!-- detailed -->[ \t]*\r?\n([\s\S]*?)^[ \t]*<!-- \/detailed -->[ \t]*(?:\r?\n|$)/gm,
    /<!-- detailed -->(.*?)<!-- \/detailed -->/g,
  ];
  const applyLevel = (source) => DETAILED.reduce(
    (text, passage) => text.replace(passage, level === 'detailed' ? '$1' : ''), source);

  async function loadMarkdown(path) {
    for (const code of lang === 'en' ? ['en'] : [lang, 'en']) {
      const response = await fetch(markdownUrl(path, code));
      if (!response.ok) continue;
      const text = await response.text();
      return { source: applyLevel(text), code, hasDetails: text.includes('<!-- detailed -->') };
    }
    throw new Error('No Markdown file for ' + path);
  }

  // Formulas are set aside before Markdown runs, so it does not eat their _ \ and |.
  function toHtml(source) {
    const formulas = [];
    const protectedSource = source.replace(
      /(^```[\s\S]*?^```|`[^`\n]*`)|\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/gm,
      (match, code, block, inline) => {
        if (code) return code;
        formulas.push({ tex: block ?? inline, display: block !== undefined });
        return `@@MATH${formulas.length - 1}@@`;
      },
    );
    return marked.parse(protectedSource).replace(/@@MATH(\d+)@@/g, (match, i) =>
      katex.renderToString(formulas[i].tex, { displayMode: formulas[i].display, throwOnError: false }));
  }

  function render(source) {
    const box = el('div');
    box.innerHTML = toHtml(source);

    // A small local server can refuse some pictures when a page asks for hundreds at once: ask again.
    for (const image of box.querySelectorAll('img')) {
      image.addEventListener('error', () => setTimeout(() => { image.src = image.src; }, 500), { once: true });
    }

    const used = new Set();
    for (const heading of box.querySelectorAll('h1, h2, h3, h4')) {
      const base = slug(heading.textContent);
      let id = base;
      for (let n = 2; used.has(id); n++) id = `${base}-${n}`;
      used.add(id);
      heading.id = id;
    }
	
    // Wide tables scroll inside their own box instead of widening the page.
    for (const table of box.querySelectorAll('table')) {
      const wrapper = el('div', { class: 'table', tabindex: '0' });
      table.replaceWith(wrapper);
      wrapper.append(table);
    }

    // <!-- sortable 6 --> before a table: readers can sort it, and it starts with the largest values of column 6.
    const comments = document.createTreeWalker(box, NodeFilter.SHOW_COMMENT);
    while (comments.nextNode()) {
      const marker = comments.currentNode;
      const column = marker.data.match(/^ sortable (\d+) $/);
      const table = column && marker.nextElementSibling?.querySelector('table');
      if (table) makeSortable(table, column[1] - 1);
    }
	
    for (const code of box.querySelectorAll('code.language-typemap')) {
      code.parentElement.replaceWith(regionMap(code.textContent));
    }
	
    for (const code of box.querySelectorAll('code.language-training')) {
      code.parentElement.replaceWith(trainingTable(code.textContent.trim()));
    }
    return box;
  }

  // ---------- Sortable tables ----------

  // Grades (D C E D) are worth their total, numbers their value; anything else is sorted as text.
  function sortValue(text) {
    if (/^[A-G]( [A-G])+$/.test(text)) return [...text.replace(/ /g, '')].reduce((sum, grade) => sum + 71 - grade.charCodeAt(0), 0);
    const [, below, number] = text.match(/^(<\s*)?(\d.*)/) || [];
    if (!number) return text;
    // "< 1 %" comes just under "1 %".
    return parseFloat(number.replace(/\s|,(?=\d{3})/g, '').replace(',', '.')) - (below ? 0.001 : 0);
  }

  function makeSortable(table, startColumn) {
    const body = table.tBodies[0];
    const headings = [...table.tHead.rows[0].cells];
    const rows = [...body.rows].map((row) => ({ row, values: [...row.cells].map((cell) => sortValue(cell.textContent.trim())) }));

    const sort = (column, descending) => {
      const order = (a, b) => (typeof a === 'number' && typeof b === 'number' ? a - b : String(a).localeCompare(String(b), lang));
      const sorted = [...rows].sort((a, b) => order(a.values[column], b.values[column]) * (descending ? -1 : 1));
      body.append(...sorted.map(({ row }) => row));
      headings.forEach((heading) => heading.removeAttribute('aria-sort'));
      headings[column].setAttribute('aria-sort', descending ? 'descending' : 'ascending');
    };

    headings.forEach((heading, column) => {
      // A column of pictures has nothing to sort.
      if (rows.every(({ values }) => values[column] === '')) return;
      const numeric = typeof rows[0].values[column] === 'number';
      heading.replaceChildren(el('button', {
        type: 'button',
        class: 'sort',
        onclick: () => {
          const current = heading.getAttribute('aria-sort');
          sort(column, current ? current === 'ascending' : numeric);
        },
      }, ...heading.childNodes));
    });
    sort(startColumn, true);
  }

  // A ```typemap block holds "key Name" lines, then "Y= n: cells" rows.
  function regionMap(source) {
    const names = new Map();
    const rows = [];
    for (const line of source.split('\n')) {
      const region = line.match(/^([0-9A-Z])\s+(.+?)\s*$/);
      const row = line.match(/^Y=\s*\d+:\s*(.+)$/);
      if (row) rows.push(row[1].trim().split(/\s+/));
      else if (region) names.set(region[1], region[2]);
    }

    const width = rows[0].length;
    const grid = el('div', { class: 'map-grid' });
    grid.style.gridTemplateColumns = `repeat(${width}, minmax(0, 1fr))`;
    grid.append(...rows.flatMap((row, y) => row.map((key, x) => {
      const cell = el('div');
      if (row[x + 1] !== undefined && row[x + 1] !== key) cell.classList.add('edge-right');
      if (rows[y + 1] && rows[y + 1][x] !== key) cell.classList.add('edge-bottom');
      return cell;
    })));

    // Each name sits in the middle of its area.
    const labels = [...names].map(([key, name]) => {
      const cells = rows.flatMap((row, y) => row.flatMap((value, x) => (value === key ? [[x, y]] : [])));
      const middle = (axis, size) => (cells.reduce((sum, cell) => sum + cell[axis] + 0.5, 0) / cells.length) / size * 100;
      const label = el('span', { class: 'map-name' }, name);
      label.style.left = `${middle(0, width)}%`;
      label.style.top = `${middle(1, rows.length)}%`;
      return label;
    });

    const pair = (className, first, second) => el('div', { class: className }, el('span', {}, first), el('span', {}, second));
    return el('figure', { class: 'map', role: 'group', 'aria-label': t.region },
      pair('map-side', t.closeTo, t.intoSpace),
      el('div', { class: 'map-figure' },
        pair('map-corners', t.marks, t.passes),
        el('div', { class: 'map-area' }, grid, ...labels),
        pair('map-corners', t.guards, t.scores),
        pair('map-axis', `← ${t.defence}`, `${t.attack} →`)));
  }

  // ---------- Training paths ----------

  // A ```training block names a JSON file: for each pair of types, what to train.
  const files = new Map();
  function trainingTable(file) {
    const box = el('div', { class: 'training' });
    if (!files.has(file)) files.set(file, fetch(new URL(file, pageUrl(FOLDER))).then((response) => response.json()));
    files.get(file).then((data) => fillTraining(box, data));
    return box;
  }

  function fillTraining(box, data) {
    const which = lang === 'fr' ? 1 : 0;
    const name = (type) => data.types[type][which];
    const what = (step) => {
      const cards = step.cards.map((card) => card[which]).join(' + ');
      return step.combo ? [el('b', {}, step.combo[which]), `: ${cards}`] : [el('b', {}, cards)];
    };
    const chance = (share) => t.chances[share >= 0.8 ? 0 : share >= 0.5 ? 1 : share >= 0.2 ? 2 : 3];

    const body = el('tbody');
    const show = (from) => body.replaceChildren(...data.types.flatMap((_, to) => {
      const path = data.paths[`${from}-${to}`];
      if (!path) return [];
      if (path.share < 0.05) {
        return el('tr', {}, el('th', { scope: 'row' }, name(to)), el('td', { colspan: '3' }, t.noPath));
      }
      const training = path.steps.length === 1 ? [el('div', {}, ...what(path.steps[0]))]
        : path.steps.map((step, i) => el('div', {}, `${i ? t.then : t.first} `, ...what(step), ` (${t.until} ${name(step.to)})`));
      return el('tr', {}, el('th', { scope: 'row' }, name(to)), el('td', {}, ...training),
        el('td', {}, String(path.sessions)), el('td', {}, chance(path.share)));
    }));

    const select = el('select', { onchange: () => show(Number(select.value)) },
      ...data.types.map((_, type) => el('option', { value: type }, name(type))));
    show(0);
    box.append(
      el('label', { class: 'training-from' }, t.current, select),
      el('div', { class: 'table', tabindex: '0' }, el('table', {},
        el('thead', {}, el('tr', {}, ...[t.target, t.train, t.sessions, t.works].map((title) => el('th', { scope: 'col' }, title)))),
        body)));
  }

  // ---------- Search ----------

  let index;

  // One entry per heading of every page, built the first time someone searches.
  function searchIndex() {
    index ??= Promise.all(PAGES.map(async (page) => {
      const { source } = await loadMarkdown(page.path);
      const entries = [];
      let entry;
      for (const node of render(source).children) {
        if (/^H[1-4]$/.test(node.tagName)) {
          entry = { page, id: node.id, heading: node.textContent, text: '' };
          entries.push(entry);
        } else if (entry) entry.text += ' ' + node.textContent;
      }
      return entries;
    })).then((lists) => lists.flat());
    return index;
  }

  function searchBox() {
    const results = el('ul', { class: 'results', hidden: '' });
    const input = el('input', { type: 'search', placeholder: t.search, 'aria-label': t.search });
    input.addEventListener('input', async () => {
      const words = plain(input.value).split(/\s+/).filter(Boolean);
      if (!words.length) { results.hidden = true; return; }
      const entries = await searchIndex();
      const has = (text) => words.every((word) => plain(text).includes(word));
      const found = entries.filter((entry) => has(`${entry.heading} ${entry.text}`))
        .sort((a, b) => has(b.heading) - has(a.heading)).slice(0, 8);
      results.replaceChildren(...found.map((entry) => el('li', {}, el('a', {
        href: `${pageUrl(entry.page.path)}#${entry.id}`, onclick: () => { results.hidden = true; closePanel(); },
      }, el('strong', {}, entry.heading), el('span', {}, entry.page.title[lang])))));
      if (!found.length) results.append(el('li', { class: 'empty' }, t.noResult));
      results.hidden = false;
    });
    input.addEventListener('keydown', (event) => { if (event.key === 'Escape') results.hidden = true; });
    return el('div', { class: 'search', role: 'search' }, input, results);
  }

  // ---------- Page frame ----------

  function menuLinks() {
    const link = (path, label) => el('a', {
      href: pageUrl(path), ...(path === PAGE ? { 'aria-current': 'page' } : {}),
    }, label);
    return [link('', t.intro), ...SECTIONS.flatMap((section) => [
      el('div', { class: 'menu-title' }, section.title[lang]),
      ...section.pages.map((page) => link(page.path, page.title[lang])),
    ])];
  }

  // A group of buttons, one of them pressed. Its name is only shown where the CSS says so.
  function choice(label, options, selected, onPick) {
    const buttons = options.map(([value, text, attributes]) => el('button', {
      type: 'button', class: 'button', 'data-value': value, 'aria-pressed': value === selected,
      onclick: () => onPick(value), ...attributes,
    }, text));
    return el('div', { class: 'choice', role: 'group', 'aria-label': label },
      el('div', { class: 'choice-buttons' }, ...buttons),
      el('span', { class: 'choice-label' }, label));
  }

  function themeChoice() {
    const group = choice(t.theme, [['light', t.light], ['dark', t.dark]], document.documentElement.dataset.theme, (theme) => {
      document.documentElement.dataset.theme = theme;
      saveSetting('theme', theme);
      document.querySelectorAll('.theme-choice button').forEach((button) => {
        button.setAttribute('aria-pressed', button.dataset.value === theme);
      });
    });
    group.classList.add('theme-choice');
    return group;
  }

  function levelChoice() {
    const group = choice(t.level, [['simple', t.simple], ['detailed', t.detailed]], level, (value) => {
      saveSetting('level', value);
      // Some headings only exist in one of the two modes, so drop the anchor.
      history.replaceState(null, '', location.pathname + location.search);
      location.reload();
    });
    group.classList.add('level-choice');
    return group;
  }

  function languageChoice() {
    const group = choice(t.language, [['en', 'EN', { lang: 'en', 'aria-label': 'English' }],
      ['fr', 'FR', { lang: 'fr', 'aria-label': 'Français' }]], lang, (code) => {
      saveSetting('lang', code);
      location.reload();
    });
    group.classList.add('languages');
    return group;
  }

  const panel = el('div', { class: 'panel', id: 'panel', hidden: '' });
  const contentsButton = el('button', {
    type: 'button', class: 'button contents-button', 'aria-expanded': 'false', 'aria-controls': 'panel',
    onclick: () => {
      panel.hidden = !panel.hidden;
      contentsButton.setAttribute('aria-expanded', !panel.hidden);
    },
  }, t.contents);

  function closePanel() {
    panel.hidden = true;
    contentsButton.setAttribute('aria-expanded', 'false');
  }

  // The explanation level sits under the menu, on pages that have detailed passages.
  const levelSlots = [0, 1].map(() => el('div', { class: 'level-slot' }));

  const header = el('header', { class: 'header' },
    el('a', { class: 'brand', href: pageUrl('') }, 'NPFC', el('span', {}, 'docs')),
    searchBox(),
    languageChoice(),
    themeChoice(),
    contentsButton);

  const article = el('article');
  const toc = el('nav', { class: 'toc-inner', 'aria-label': t.onPage });
  const panelToc = el('div');
  panel.append(searchBox(), el('nav', { class: 'menu', 'aria-label': t.menu }, ...menuLinks()), levelSlots[1], themeChoice(), panelToc);
  panel.addEventListener('click', (event) => { if (event.target.closest('a')) closePanel(); });
  document.addEventListener('keydown', (event) => { if (event.key === 'Escape') closePanel(); });

  document.body.append(
    el('a', { class: 'skip', href: '#content' }, t.skip),
    header,
    panel,
    el('div', { class: 'layout' },
      el('nav', { class: 'sidebar', 'aria-label': t.menu }, el('div', { class: 'menu sticky' }, ...menuLinks(), levelSlots[0])),
      el('main', { id: 'content', tabindex: '-1' }, article),
      el('aside', { class: 'toc' }, toc)));

  // ---------- Table of contents ----------

  function buildToc() {
    const headings = [...article.querySelectorAll('h2, h3')];
    if (!PAGE || !headings.length) return;
    const lists = [toc, panelToc].map((target) => {
      const links = headings.map((heading) => el('a', {
        href: '#' + heading.id, class: heading.tagName.toLowerCase(),
      }, heading.textContent));
      target.append(el('div', { class: 'toc-title' }, t.onPage), ...links);
      return links;
    });
    toc.append(el('a', { class: 'to-top', href: '#content' }, t.top));

    // Highlight the section being read.
    let current;
    function spy() {
      let next = 0;
      headings.forEach((heading, i) => { if (heading.getBoundingClientRect().top <= 120) next = i; });
      const atBottom = scrollY > 0 && innerHeight + scrollY >= document.documentElement.scrollHeight - 4;
      if (atBottom) next = headings.length - 1;
      if (next === current) return;
      current = next;
      for (const links of lists) {
        links.forEach((link, i) => {
          if (i === next) link.setAttribute('aria-current', 'location');
          else link.removeAttribute('aria-current');
        });
      }
      // Keep the highlighted entry visible in a long table of contents.
      const active = lists[0][next];
      if (active.offsetTop < toc.scrollTop || active.offsetTop > toc.scrollTop + toc.clientHeight - 40) {
        toc.scrollTop = active.offsetTop - toc.clientHeight / 2;
      }
    }
    addEventListener('scroll', spy, { passive: true });
    spy();
  }

  // The home page lists every page where its Markdown says <!-- pages -->.
  function pageList() {
    return el('ul', { class: 'page-list' }, ...PAGES.map((page) => el('li', {},
      el('a', { href: pageUrl(page.path) }, page.title[lang]),
      el('span', {}, page.summary[lang]))));
  }

  // ---------- Load ----------

  loadMarkdown(PAGE).then(({ source, code, hasDetails }) => {
    const [before, after] = source.split('<!-- pages -->');
    article.lang = code;
    article.append(...render(before).childNodes);
    if (after !== undefined) article.append(pageList(), ...render(after).childNodes);
    if (code !== lang) article.prepend(el('p', { class: 'notice', lang }, t.untranslated));
    if (PAGE && hasDetails) levelSlots.forEach((slot) => slot.append(levelChoice()));

    const title = article.querySelector('h1');
    document.title = PAGE && title ? `${title.textContent} - NPFCdocs` : 'NPFCdocs';
    buildToc();
    if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
  }).catch((error) => {
    console.error(error);
    article.append(el('p', { class: 'notice' }, t.missing));
  });
})();
