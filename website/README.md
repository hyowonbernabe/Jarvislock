# The Jarvislock website

Plain files. No build step: open `index.html` through any web server, or put the folder on any free host as it is.

| File | What it is |
|---|---|
| `index.html` | All text. It works without JavaScript |
| `style.css` | The look |
| `app.js` | The live demo, the hero picker, and fresh facts from GitHub |
| `heroes.js` | A saved copy of the "Quick" notes of every hero, for when GitHub cannot be reached |
| `img/` | Pictures, see below |
| `fonts/` | Three open fonts with their licences |

**It keeps itself current.** When someone opens the page, it reads the "Last updated" line, the install prompt and the counts from the `README.md` of this repository, the notes of the hero they pick from `knowledge/heroes/`, and the number of stars. If the wording of those lines changes, look at the end of `app.js`. The copies written in the page are the fallback.

**When the site has an address,** put it in front of `img/share.png` in `index.html`, so the picture shows when someone shares the link.

**Pictures.** Drawn for Jarvislock: `back`, `coach`, `street`, `nice`, `thumb`, `press`, `brass`, `print`, `how-*`, `badge-*`, `icon` and `share`. From the game, and property of Valve: `hero/`, `card/`, `name/`, `ability/`, `item/` and `shelf.webp`, which shows the items. The game pictures come from [deadlock-api.com](https://deadlock-api.com).
