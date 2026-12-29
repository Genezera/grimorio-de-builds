/* Conquerors of Wraeclast: progress of the eight challenges, faction tabs and troop filter.
   The page is complete without this file: the generator (tools/build_conquerors.py) writes all the text. */
(() => {
  const KEY = 'conquerors1:progress';
  const pt = document.documentElement.lang === 'pt-BR';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  let state = {};
  try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { /* no storage: progress lasts until the page closes */ }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* same */ } };

  const FACTIONS = $$('[data-faction-tab]').map(b => b.dataset.factionTab);
  const faction = () => FACTIONS.includes(state.faction) ? state.faction : FACTIONS[0];

  /* ---------- progress */
  function value(section) {
    const number = $('[data-number]', section);
    if (number) return Number(state.level) || 0;
    if (section.id === 'commander') return $$(`[data-check^="build:${faction()}:"]`).filter(i => i.checked).length;
    return $$('[data-check]', section).filter(i => i.checked).length;
  }

  function ring(svg, fraction) {
    const circle = $('.rv', svg);
    const length = 2 * Math.PI * circle.r.baseVal.value;
    circle.style.opacity = fraction ? 1 : 0;   // an empty ring would still draw its round cap
    circle.setAttribute('stroke-dasharray', `${(length * Math.min(1, fraction)).toFixed(1)} ${length.toFixed(1)}`);
  }

  function update() {
    let done = 0;
    for (const section of $$('.ch')) {
      const goal = Number(section.dataset.goal);
      const now = Math.min(goal, value(section));
      const complete = now >= goal;
      done += complete;
      section.classList.toggle('complete', complete);
      $('.ch-prog strong', section).textContent = `${now}/${goal}`;
      ring($('.ch-prog .ring', section), now / goal);
      const link = $(`.chnav a[href="#${section.id}"]`);
      link.classList.toggle('ok', complete);
      ring($('.ring', link), now / goal);
    }
    $('.count b').firstChild.textContent = done;
    ring($('.count .ring'), done / 8);
    $$('.track li').forEach((li, i) => li.classList.toggle('got', done > i));
  }

  function restore() {
    for (const input of $$('[data-check]')) {
      input.checked = !!state[input.dataset.check];
      input.closest('.chk').classList.toggle('on', input.checked);
    }
    for (const input of $$('[data-number]')) input.value = Number(state.level) || 0;
  }

  function setLevel(n) {
    state.level = Math.max(0, Math.min(100, Math.round(n) || 0));
    save(); restore(); update();
  }

  document.addEventListener('change', e => {
    const input = e.target;
    if (input.matches('[data-check]')) {
      state[input.dataset.check] = input.checked;
      input.closest('.chk').classList.toggle('on', input.checked);
      save(); update();
    }
    if (input.matches('[data-number]')) setLevel(input.value);
    if (input.matches('[data-troops]')) filterTroops();
  });
  document.addEventListener('click', e => {
    const step = e.target.closest('[data-step]');
    if (step) setLevel((Number(state.level) || 0) + Number(step.dataset.step));
    const tab = e.target.closest('[data-faction-tab]');
    if (tab) { state.faction = tab.dataset.factionTab; save(); showFaction(); update(); }
  });
  $('#reset').addEventListener('click', () => {
    if (!confirm(pt ? 'Apagar o progresso desta página neste navegador?' : 'Erase this page’s progress in this browser?')) return;
    state = {}; save(); restore(); showFaction(); update();
  });

  /* ---------- stronghold: one faction at a time */
  function showFaction() {
    for (const tab of $$('[data-faction-tab]')) tab.setAttribute('aria-pressed', tab.dataset.factionTab === faction());
    for (const panel of $$('[data-faction-panel]')) panel.hidden = panel.dataset.factionPanel !== faction();
  }

  /* ---------- troop table */
  function filterTroops() {
    const [group, kind] = $$('[data-troops]').map(s => s.value);
    let shown = 0;
    for (const row of $$('.troops tbody tr')) {
      const hit = (!group || row.dataset.faction === group) && (!kind || row.dataset.tags.split(' ').includes(kind));
      row.hidden = !hit;
      shown += hit;
    }
    $('#troopCount').textContent = pt ? `${shown} tropas` : `${shown} troops`;
  }

  /* ---------- decoration */
  function embers() {
    const canvas = $('#embers');
    if (!canvas || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const ctx = canvas.getContext('2d');
    let w, h, sparks = [];
    const size = () => {
      w = canvas.width = innerWidth; h = canvas.height = innerHeight;
      sparks = Array.from({ length: Math.min(40, Math.round(w * h / 30000)) }, () => ({ x: Math.random() * w, y: Math.random() * h, r: .6 + Math.random() * 1.8, speed: .15 + Math.random() * .45, phase: Math.random() * 6 }));
    };
    const draw = () => {
      if (!document.hidden) {
        ctx.clearRect(0, 0, w, h);
        for (const s of sparks) {
          s.y -= s.speed; s.x += Math.sin(s.phase += .012) * .3;
          if (s.y < 0) s.y = h;
          ctx.fillStyle = `rgba(255,120,82,${(.22 + .2 * Math.sin(s.phase)).toFixed(2)})`;
          ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.fill();
        }
      }
      requestAnimationFrame(draw);
    };
    addEventListener('resize', size, { passive: true });
    size(); draw();
  }

  restore(); showFaction(); update(); filterTroops(); embers();
})();
