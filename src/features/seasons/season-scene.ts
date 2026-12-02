const seasonNames = ['spring', 'summer', 'autumn', 'winter'] as const;
type Season = typeof seasonNames[number];
type Mode = Season | 'auto';
const storageKey = 'travel-memories:home:season';

function isMode(value: unknown): value is Mode {
  return value === 'auto' || seasonNames.some(season => season === value);
}

function currentSeason(): Season {
  // March starts spring; December through February belong to winter.
  return seasonNames[Math.floor(((new Date().getMonth() + 10) % 12) / 3)];
}

function mountScene(root: HTMLElement) {
  const stage = root.querySelector<HTMLButtonElement>('[data-stage]')!;
  const controls = root.querySelector<HTMLElement>('[data-controls]')!;
  const choices = Array.from(controls.querySelectorAll<HTMLButtonElement>('[data-choice]'));
  const title = controls.querySelector<HTMLElement>('[data-title]')!;
  const motion = controls.querySelector<HTMLButtonElement>('[data-motion]')!;
  const status = root.querySelector<HTMLElement>('[data-status]')!;
  const message = root.querySelector<HTMLElement>('[data-message]')!;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let mode: Mode = 'auto';
  let selected: Season | undefined;
  let pending = 0;
  let picture: HTMLImageElement | undefined;
  let inView = false;
  let paused = false;
  let midnightTimer: number | undefined;

  try {
    const saved = sessionStorage.getItem(storageKey);
    if (isMode(saved)) mode = saved;
  } catch { /* Browsing without storage still supports manual selection. */ }

  function updateMotion() {
    const still = reduce.matches || paused;
    root.toggleAttribute('data-still', still);
    root.toggleAttribute('data-playing', !still && inView && !document.hidden);
    motion.toggleAttribute('data-paused', paused);
    motion.title = paused ? '播放小景动画' : '暂停小景动画';
    motion.setAttribute('aria-label', motion.title);
  }

  async function showSeason() {
    const season = mode === 'auto' ? currentSeason() : mode;
    const button = choices.find(choice => choice.dataset.choice === season)!;
    for (const choice of choices) {
      choice.setAttribute('aria-pressed', String(choice.dataset.choice === mode));
      choice.toggleAttribute('data-current', choice === button);
    }
    if (season === selected) return;
    selected = season;
    const request = ++pending;
    stage.disabled = true;
    stage.removeAttribute('data-action');
    stage.setAttribute('aria-busy', 'true');
    message.textContent = '';

    const next = new Image(1152, 160);
    next.className = 'scene-strip';
    next.alt = '';
    next.draggable = false;
    next.src = button.dataset.src!;
    try {
      await next.decode();
    } catch {
      if (request !== pending) return;
      picture?.remove();
      picture = undefined;
      selected = undefined; // Selecting the same season retries its image.
      title.textContent = button.dataset.title!;
      message.textContent = '小景加载失败，可点季节重试';
      status.textContent = message.textContent;
      stage.removeAttribute('aria-busy');
      stage.setAttribute('aria-label', message.textContent);
      return;
    }
    if (request !== pending) return;
    picture?.remove();
    picture = next;
    stage.append(next);
    root.style.setProperty('--idle-period', season === 'winter' ? '4.8s' : '2.4s');
    title.textContent = button.dataset.title!;
    stage.title = '轻点' + ' · ' + button.dataset.action;
    stage.setAttribute('aria-label', button.dataset.description + '点按' + button.dataset.action);
    stage.removeAttribute('aria-busy');
    stage.disabled = false;
    status.textContent = (mode === 'auto' ? '随季节，' : '') + button.getAttribute('aria-label');
  }

  function syncCalendar() {
    clearTimeout(midnightTimer);
    if (document.hidden) return;
    void showSeason();
    if (mode === 'auto') {
      const tomorrow = new Date();
      tomorrow.setHours(24, 0, 0, 0);
      midnightTimer = window.setTimeout(syncCalendar, tomorrow.getTime() - Date.now());
    }
  }

  for (const button of choices) {
    button.addEventListener('click', () => {
      const chosen = button.dataset.choice;
      if (!isMode(chosen)) return;
      mode = chosen;
      try {
        if (mode === 'auto') sessionStorage.removeItem(storageKey);
        else sessionStorage.setItem(storageKey, mode);
      } catch { /* Keep the choice in memory when storage is unavailable. */ }
      syncCalendar();
    });
  }
  stage.addEventListener('click', () => {
    if (reduce.matches || paused) {
      stage.toggleAttribute('data-action');
    } else {
      stage.setAttribute('data-action', '');
    }
  });
  stage.addEventListener('animationend', () => stage.removeAttribute('data-action'));
  motion.addEventListener('click', () => {
    paused = !paused;
    stage.removeAttribute('data-action');
    updateMotion();
  });
  reduce.addEventListener('change', () => {
    stage.removeAttribute('data-action');
    updateMotion();
  });
  new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting;
    updateMotion();
  }).observe(stage);
  document.addEventListener('visibilitychange', () => {
    updateMotion();
    syncCalendar();
  });
  window.addEventListener('pageshow', syncCalendar);
  controls.hidden = false;
  updateMotion();
  syncCalendar();
}

document.querySelectorAll<HTMLElement>('[data-season-scene]').forEach(mountScene);
