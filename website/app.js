// Jarvislock website. The page works without this file: it adds the live demo, the hero picker and fresh numbers from GitHub.
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)]
const RAW = 'https://raw.githubusercontent.com/hyowonbernabe/Jarvislock/main/'
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches

// ---- the status, with the same words and signs as the one over the game
const SIGN = { ready: ['check', 'Ready'], listening: ['mic', 'Listening'], thinking: ['dots', 'Thinking'], speaking: ['speaker', 'Speaking'], starting: ['ring', 'Starting'], off: ['check', ''] }
function show(status, state) {
  const [sign, word] = SIGN[state]
  status.dataset.state = state
  $('.sg', status).setAttribute('href', '#s-' + sign)
  $('text', status).textContent = word
  status.setAttribute('aria-label', 'The on-screen status: ' + (word || 'hidden'))
}
const wait = ms => new Promise(r => setTimeout(r, ms))
async function write(node, text, go, ms = 38) {
  for (let i = 1; i <= text.length && go(); i++) { node.textContent = text.slice(0, i) + '|'; await wait(ms) }
  if (go()) node.textContent = text
}

// ---- opening screen: the four abilities can be pressed
{
  const hud = $('#hero-hud'), status = $('.status', hud), me = $('.me', hud), coach = $('.coach', hud), box = $('.box', hud)
  let run = 0
  const vis = (el, on) => { el.style.visibility = on ? 'visible' : 'hidden' }
  const acts = {
    async talk(go) {
      vis(me, false); vis(coach, false); show(status, 'listening'); await wait(900); if (!go()) return
      vis(me, true); await wait(1100); if (!go()) return
      show(status, 'thinking'); await wait(1300); if (!go()) return
      show(status, 'speaking'); vis(coach, true); await wait(4200); if (!go()) return
      show(status, 'ready')
    },
    async type(go) {
      vis(me, false); vis(coach, false); show(status, 'ready'); box.classList.add('on')
      await write($('.q', box), 'how do I beat Lash', go); await wait(700); if (!go()) return
      box.classList.remove('on'); show(status, 'thinking'); await wait(1300); if (!go()) return
      show(status, 'speaking'); await wait(2600); if (!go()) return
      show(status, 'ready')
    },
    async hush(go) { vis(me, false); show(status, 'speaking'); vis(coach, true); await wait(1100); if (!go()) return; vis(coach, false); show(status, 'ready') },
    async start(go) { vis(me, false); vis(coach, false); show(status, 'starting'); await wait(1900); if (!go()) return; show(status, 'ready') },
  }
  const start = name => { const mine = ++run; box.classList.remove('on'); acts[name](() => mine === run) }
  $$('[data-act]').forEach(b => b.onclick = () => start(b.dataset.act))
  if (!calm) setTimeout(() => run || start('talk'), 1300)
}

// ---- try it: one key, tap to talk, hold to type
{
  const key = $('#key'), status = $('#try-status'), box = $('#try-box'), HOLD = 350
  let talk = $('#talk-haze'), run = 0, timer = 0, held = false, down = false
  talk.classList.add('on')
  const pick = name => {
    run++; box.classList.remove('on'); show(status, 'ready')
    talk.classList.remove('on'); talk = $('#talk-' + name); delete talk.dataset.step; talk.classList.add('on')
    $$('[data-talk]').forEach(b => b.setAttribute('aria-pressed', b.dataset.talk === name))
  }
  async function answer(go) {
    show(status, 'thinking'); await wait(calm ? 300 : 1400); if (!go()) return
    show(status, 'speaking'); talk.dataset.step = 2; await wait(5200); if (!go()) return
    show(status, 'ready')
  }
  async function tap() {
    if (status.dataset.state === 'speaking') { run++; return show(status, 'ready') }   // hush
    const mine = ++run, go = () => mine === run
    talk.dataset.step = 0; show(status, 'listening'); await wait(700); if (!go()) return
    talk.dataset.step = 1; await wait(1500); if (go()) answer(go)
  }
  async function hold() {
    const mine = ++run, go = () => mine === run, q = $('.me', talk).textContent
    talk.dataset.step = 0; show(status, 'ready'); box.classList.add('on')
    await write($('.q', box), q.length > 46 ? 'What do I buy?' : q, go); await wait(600); if (!go()) return
    box.classList.remove('on'); talk.dataset.step = 1; answer(go)
  }
  key.classList.add('new')
  const press = () => { if (down) return; down = true; key.classList.remove('new'); held = false; key.classList.add('down'); timer = setTimeout(() => { held = true; hold() }, HOLD) }
  const release = () => { if (!down) return; down = false; key.classList.remove('down'); clearTimeout(timer); if (!held) tap() }
  key.onpointerdown = e => { if (e.button === 0) { key.setPointerCapture(e.pointerId); press() } }
  key.onpointerup = release; key.onpointercancel = release
  key.oncontextmenu = e => e.preventDefault()
  key.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); press() } }
  key.onkeyup = e => { if (e.key === 'Enter' || e.key === ' ') release() }
  key.onblur = release
  const seen = () => { const r = $('#try').getBoundingClientRect(); return r.top < innerHeight * .6 && r.bottom > innerHeight * .4 }
  addEventListener('keydown', e => { if (e.key === 'F8' && !e.repeat && seen()) { e.preventDefault(); press() } })
  addEventListener('keyup', e => { if (e.key === 'F8') release() })
  $$('[data-talk]').forEach(b => b.onclick = () => { pick(b.dataset.talk); tap() })
}

// ---- hero picker
{
  const box = $('#dossier'), field = (md, k) => (md.match(new RegExp('\\*\\*' + k + ':\\*\\* (.*)')) || [])[1]
  const tidy = s => { s = s.replace(/\s*\((judgment|stats)(, (judgment|stats))*\)/g, '').trim(); return s[0].toUpperCase() + s.slice(1) }
  const fill = t => { for (const k in t) if (t[k]) $(`[data-f=${k}]`, box).textContent = tidy(t[k]) }
  const slugOf = n => n.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
  const names = line => { const t = line.replace(/\([^)]*\)/g, '').replace(/ against [^,.]*/g, ''); return ITEMS.filter(n => t.includes(n)).sort((a, b) => t.indexOf(a) - t.indexOf(b)) }
  const shelf = list => list.length && $('.against ul', box).replaceChildren(...list.map(n => {
    const li = document.createElement('li'), img = Object.assign(new Image(144, 144), { alt: '', src: `img/item/${slugOf(n)}.webp`, onerror: () => img.remove() })
    li.append(img, n); return li
  }))
  let now = 'lash'
  async function choose(a) {
    const slug = now = a.dataset.hero, h = HEROES[slug]
    $$('[aria-current]', $('#grid')).forEach(x => x.removeAttribute('aria-current')); a.setAttribute('aria-current', 'true')
    box.style.setProperty('--c', h.color)
    $('.portrait', box).src = `img/card/${slug}.webp`
    const name = $('h3 img', box); name.src = `img/name/${slug}.webp`; name.alt = h.name
    $('.kit', box).style.setProperty('--kit', `url(img/ability/${slug}.webp)`)
    $('.tags', box).replaceChildren(...h.tags.map(t => Object.assign(document.createElement('li'), { textContent: t })))
    fill({ does: h.does, weak: h.weak, dont: h.dont }); shelf(h.buy)
    const more = $('.more', box); more.href = a.href; more.textContent = 'Read all the notes on ' + h.name
    box.classList.remove('swap'); void box.offsetWidth; box.classList.add('swap')
    try {
      const r = await fetch(RAW + h.page)
      const quick = r.ok && (await r.text()).split('## Quick')[1]?.split('\n## ')[0]
      if (quick && now === slug) { fill({ does: field(quick, 'What they do'), weak: field(quick, 'Weak to'), dont: field(quick, 'Do not') }); shelf(names(field(quick, 'Buy against them') || '')) }
    } catch { /* no internet or no GitHub: the copy in heroes.js stays */ }
  }
  $('#grid').onclick = e => {
    const a = e.target.closest('[data-hero]')
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return
    e.preventDefault(); choose(a)
    const top = box.getBoundingClientRect().top
    if (top > innerHeight * .7) box.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' })
  }
}

// ---- copy the prompt
$('#copy').onclick = async e => {
  const b = e.currentTarget, text = $('#prompt').textContent
  try { await navigator.clipboard.writeText(text); b.textContent = 'Copied. Paste it in Claude' }
  catch { getSelection().selectAllChildren($('#prompt')); b.textContent = 'Press Ctrl+C to copy' }
  setTimeout(() => { b.textContent = 'Copy the prompt' }, 4000)
}

// ---- fresh facts from GitHub. Whatever fails keeps the copy that is written in the page
const put = (sel, text) => { if (text) $$(sel).forEach(el => { el.textContent = text }) }
fetch(RAW + 'README.md').then(r => r.ok ? r.text() : Promise.reject()).then(md => {
  const part = n => (md.split(`<!-- ${n} -->`)[1] || '').split(`<!-- /${n} -->`)[0]
  const line = part('stamp'), day = '(\\d{1,2} \\w+ \\d{4})', get = re => line.match(new RegExp(re)) || []
  const [, updated] = get('Last updated: ' + day), note = get(`up to \\*\\*${day}\\*\\* \\(\\[([^\\]]+)\\]\\((knowledge/patches/[\\w-]+\\.md)\\)`)
  if (!updated || !note[3]) return
  put('[data-updated]', updated); put('[data-patch-date]', note[1]); put('[data-patch-title]', note[2])
  $('[data-patch-link]').href = 'https://github.com/hyowonbernabe/Jarvislock/blob/main/' + note[3]
  put('[data-balance]', get('Last balance patch: ' + day)[1]); put('[data-rates]', get(`Win rates: (${day} to ${day})`)[1])
  put('#fresh', 'Read from GitHub just now.')
  for (const [k, re] of Object.entries({ heroes: /All (\d+) heroes/, items: /All (\d+) items/, picks: /The (\d+) free holiday picks/, builds: /(\d+) community builds/ })) put(`[data-n=${k}]`, md.match(re)?.[1])
  const matches = md.match(/about ([\d.]+) million matches/)?.[1]; put('[data-n=matches]', matches && matches + 'm')
  const prompt = part('install-prompt').match(/```text\r?\n([\s\S]+?)\r?\n```/)
  if (prompt) $('#prompt').textContent = prompt[1]
}).catch(() => {})
fetch('https://api.github.com/repos/hyowonbernabe/Jarvislock').then(r => r.ok ? r.json() : Promise.reject()).then(({ stargazers_count: n }) => {
  if (!Number.isInteger(n) || n < 1) return
  $$('[data-stars]').forEach(el => { el.hidden = false; el.textContent = n.toLocaleString('en') })
  $('[data-stars-line]').textContent = (n === 1 ? 'player has starred it. ' : 'players have starred it. ') + $('[data-stars-line]').textContent
}).catch(() => {})
