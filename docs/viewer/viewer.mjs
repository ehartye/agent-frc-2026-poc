import { drawEnvelope, fieldRenderer } from './scene.mjs';

const el = id => document.getElementById(id);
const seconds = time => time.toFixed(2) + ' s';
const replayFolder = new URL('./replays/', import.meta.url);
const namedContexts = {
  'open-depot': 'Lane clear',
  'shared-depot': 'Shared lane',
  'offset-partner': 'Later partner arrival',
};

async function json(url) {
  const result = await fetch(url);
  if (!result.ok) throw Error('Could not load ' + new URL(url).pathname.split('/').at(-1) + '.');
  return result.json();
}

function applyDelta(before, changes) {
  if (!changes) return before;
  const after = { ...before };
  for (const [id, value] of Object.entries(changes)) {
    if (value === null) delete after[id];
    else after[id] = value;
  }
  return after;
}

function unpack(frames, focal) {
  let robots = {}, pieces = {};
  return frames.map(frame => {
    robots = applyDelta(robots, frame.robots);
    pieces = applyDelta(pieces, frame.pieces);
    const plan = robots[focal].parts.BUMPERS.plan;
    const position = [0, 1].map(axis => {
      const values = plan.map(point => point[axis]);
      return (Math.min(...values) + Math.max(...values)) / 2;
    });
    return { t: frame.t, robots, pieces, position };
  });
}

function frameIndex(frames, time) {
  let lo = 0, hi = frames.length;
  while (lo + 1 < hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (frames[mid].t <= time) lo = mid;
    else hi = mid;
  }
  return lo;
}

async function start() {
  const manifest = await json(new URL('index.json', replayFolder));
  const { kernelRevision, role, concepts, contexts, season } = manifest;
  const game = new URL('https://raw.githubusercontent.com/ehartye/frc-design-kernel/' + kernelRevision + '/seasons/' + season + '/field/');
  const [authored, extracted] = await Promise.all([
    json(new URL('authored.json', game)),
    json(new URL('extracted.json', game)),
  ]);
  const paintField = fieldRenderer(el('field'), {
    boundary: authored.boundary,
    items: extracted.items,
  }, role.robot);
  const candidate = el('candidate'), context = el('context');
  for (const { id, model } of concepts) {
    const output = model.outputs[0].face === 'back' ? 'Rear release' : 'Front release';
    candidate.add(new Option(output, id));
  }
  for (const { id } of contexts) context.add(new Option(namedContexts[id] ?? id, id));
  const params = new URL(location.href).searchParams;
  candidate.value = concepts.some(row => row.id === params.get('candidate')) ? params.get('candidate') : 'opposed-face';
  context.value = contexts.some(row => row.id === params.get('context')) ? params.get('context') : 'shared-depot';
  el('window-text').textContent = 'Study window ' + role.window.join('–') + ' s';

  const cache = new Map();
  let current, time = 0, yaw = 132, loading = 0, request, previous = 0;
  let eventControls = [];
  const seek = el('seek'), play = el('play');

  function redrawModel() {
    if (current) drawEnvelope(el('model'), current.model, yaw, current.frames[0].robots[role.robot].parts.BUMPERS.band);
  }

  function render(next) {
    if (!current) return;
    time = Math.max(0, Math.min(next, current.observationHorizon));
    seek.value = time;
    el('clock').textContent = seconds(time);
    seek.setAttribute('aria-valuetext', seconds(time));
    const index = frameIndex(current.frames, time);
    const staged = new Set(current.stagedIds.filter(id => (current.releases.get(id) ?? Infinity) > time));
    paintField(current.frames[index], current.frames.slice(0, index + 1).map(frame => frame.position), staged);
    const landed = current.landings.filter(event => event.t <= time).length;
    el('chute-status').textContent = staged.size + ' staged · ' + landed + ' landed';
    const latest = eventControls.findLastIndex(({ event }) => event.t <= time);
    eventControls.forEach(({ button }, i) => {
      if (i === latest) button.setAttribute('aria-current', 'time');
      else button.removeAttribute('aria-current');
    });
    const phase = time >= current.motionEnd ? 'Referee assessment. ' : '';
    el('event-now').textContent = phase + (latest >= 0 ? eventControls[latest].label : 'Awaiting the first focal action.');
  }

  function stop() {
    cancelAnimationFrame(request);
    request = undefined;
    previous = 0;
    play.textContent = 'Play';
  }

  function animate(now) {
    const elapsed = previous ? Math.min((now - previous) / 1000, .15) : 0;
    previous = now;
    render(time + elapsed * Number(el('rate').value));
    if (time >= current.observationHorizon) stop();
    else request = requestAnimationFrame(animate);
  }

  function display(model, replay) {
    el('model-name').textContent = model.name;
    el('model').setAttribute('aria-label', model.name + ' conceptual chassis envelope and ports');
    el('model-basis').textContent = model.basis + ' A dashed leader marks a port on the far face.';
    el('dimensions').replaceChildren();
    for (const [label, value] of [
      ['Frame', model.body.frameLengthIn.value.toFixed(1) + ' × ' + model.body.frameWidthIn.value.toFixed(1) + ' in'],
      ['Max height', model.body.maxHeightIn.value + ' in'],
      ['Acquisition', model.inputs[0].face + ' face'],
      ['Release', model.outputs[0].face + ' face'],
    ]) {
      const entry = document.createElement('div');
      const term = document.createElement('dt'), fact = document.createElement('dd');
      term.textContent = label;
      fact.textContent = value;
      entry.append(term, fact);
      el('dimensions').append(entry);
    }
    el('score').textContent = 'Blue ' + replay.score.blue + ' · Red ' + replay.score.red;
    const opening = Object.keys(replay.frames[0].pieces);
    const midfield = opening.filter(id => id.startsWith('zone.neutral-zone/none/1/')).length;
    const stored = replay.stagedIds.length;
    el('stock').textContent = 'CAD start · ' + midfield + ' midfield, ' + (opening.length - midfield - stored) +
      ' at the DEPOTs, ' + stored + ' staged in the chutes.';
    const first = replay.events.find(event => event.operation === 'staff-release');
    el('jump-chute').disabled = !first;
    el('jump-chute').onclick = () => { stop(); render(first.t); };
    seek.max = replay.observationHorizon;
    el('events').replaceChildren();
    eventControls = [];
    for (const event of replay.events.filter(event => event.robot === role.robot)) {
      let label;
      switch (event.operation) {
        case 'acquire': label = 'Confirmed custody'; break;
        case 'attempt': label = 'Released toward the opening'; break;
        case 'passage': {
          const crossing = replay.assessedEvents.find(row => row.robot === role.robot && row.piece === event.piece && row.at === event.t);
          label = crossing?.credited.length ? 'Crossed with referee credit' : 'Crossed without recorded credit';
          break;
        }
        default: label = event.reason ?? event.operation.replaceAll('-', ' ');
      }
      const item = document.createElement('li'), button = document.createElement('button');
      const when = document.createElement('time');
      button.type = 'button';
      when.textContent = seconds(event.t);
      button.append(label, when);
      button.addEventListener('click', () => { stop(); render(event.t); });
      item.append(button);
      el('events').append(item);
      eventControls.push({ event, button, label });
    }
  }

  async function loadCase() {
    stop();
    current = undefined;
    const ticket = ++loading;
    const chart = contexts.find(row => row.id === context.value);
    const { model } = concepts.find(row => row.id === candidate.value);
    const url = new URL(chart.cases[candidate.value], replayFolder);
    el('status').hidden = false;
    el('status').textContent = 'Loading match replay…';
    try {
      if (!cache.has(url.href)) cache.set(url.href, await json(url));
      if (ticket !== loading) return;
      const replay = cache.get(url.href);
      const releases = new Map(replay.events.filter(event => event.operation === 'staff-release')
        .map(event => [event.piece,event.t]));
      const landings = replay.events.filter(event => event.operation === 'landed' && releases.has(event.piece));
      current = { ...replay, model, releases, landings, frames: unpack(replay.frames, role.robot) };
      el('status').hidden = true;
      el('viewer').hidden = false;
      el('context-basis').textContent = chart.basis;
      el('download').href = url.href;
      const address = new URL(location.href);
      address.searchParams.set('candidate', candidate.value);
      address.searchParams.set('context', context.value);
      history.replaceState(null, '', address);
      display(model, replay);
      redrawModel();
      render(time);
    } catch (problem) {
      if (ticket !== loading) return;
      current = undefined;
      el('status').textContent = problem.message;
    }
  }

  play.addEventListener('click', () => {
    if (!current) return;
    if (request !== undefined) { stop(); return; }
    if (time >= current.observationHorizon) render(role.window[0]);
    play.textContent = 'Pause';
    request = requestAnimationFrame(animate);
  });
  seek.addEventListener('input', () => { stop(); render(Number(seek.value)); });
  el('jump').addEventListener('click', () => { stop(); render(role.window[0]); });
  el('reset').addEventListener('click', () => { stop(); render(0); });
  el('left').addEventListener('click', () => { yaw -= 45; redrawModel(); });
  el('right').addEventListener('click', () => { yaw += 45; redrawModel(); });
  candidate.addEventListener('change', loadCase);
  context.addEventListener('change', loadCase);
  await loadCase();
  await document.fonts.ready;
  redrawModel();
  new ResizeObserver(() => render(time)).observe(el('field'));
}

start().catch(problem => { el('status').textContent = problem.message; });
