function polygon(ctx, points, fill, stroke, width = 1) {
  if (!points.length) return;
  ctx.beginPath();
  points.forEach(([x, y], index) => index ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
  ctx.closePath();
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = width; ctx.stroke(); }
}

function line(ctx, points, color, width = 1) {
  ctx.beginPath();
  points.forEach(([x, y], index) => index ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.stroke();
}

const alliance = { blue: '#71bdff', red: '#fa9385' };
const center = points => [0, 1].map(axis => {
  const values = points.map(point => point[axis]);
  return (Math.min(...values) + Math.max(...values)) / 2;
});

export function fieldRenderer(canvas, { boundary, items }, focal) {
  const layer = document.createElement('canvas');
  layer.width = canvas.width;
  layer.height = canvas.height;
  const { width, height } = layer;
  const ctx = canvas.getContext('2d');
  const board = layer.getContext('2d');
  const origin = center(boundary);
  const chutes = items.filter(item => item.of === 'thing.chute');
  const chutePlans = chutes.flatMap(chute => chute.pieces?.flatMap(piece => piece.plan) ?? []);
  const xBounds = [...boundary, ...chutePlans].map(point => point[0]);
  const yBounds = boundary.map(point => point[1]);
  const scale = Math.min((width - 36) / (Math.max(...xBounds) - Math.min(...xBounds)),
    (height - 42) / (Math.max(...yBounds) - Math.min(...yBounds)));
  const view = ([x, y]) => [width / 2 + (x - origin[0]) * scale, height / 2 - (y - origin[1]) * scale];
  board.fillStyle = '#1b344c';
  board.fillRect(0, 0, width, height);
  polygon(board, boundary.map(view), '#27484c', '#9db4bb', 2);
  board.save();
  board.clip();
  for (const item of items) {
    if (item.of === 'thing.carpet') continue;
    const colored = item.alliance === 'blue' ? '#5c8daf' : item.alliance === 'red' ? '#ab6f66' : '#7e9ca3';
    for (const piece of item.pieces ?? []) {
      const tape = piece.band[1] <= 0.003;
      polygon(board, piece.plan.map(view), tape ? colored : '#385962', tape ? null : colored);
    }
    if (item.of === 'thing.hub-opening' && item.outline) {
      polygon(board, item.outline.map(view), '#486773', colored, 2);
    }
  }
  board.restore();
  for (const chute of chutes) {
    for (const piece of chute.pieces ?? []) {
      polygon(board, piece.plan.map(view), '#385962', '#8ca6af');
    }
  }

  return function draw(snapshot, path, staged) {
    ctx.clearRect(0, 0, width, height);
    ctx.drawImage(layer, 0, 0);
    if (path.length > 1) {
      ctx.setLineDash([6, 5]);
      line(ctx, path.map(view), '#fdc890', 2);
      ctx.setLineDash([]);
    }
    for (const [id, robot] of Object.entries(snapshot.robots)) {
      const footprint = robot.parts.BUMPERS.plan;
      const [x, y] = view(center(footprint));
      polygon(ctx, footprint.map(view), alliance[robot.alliance.toLowerCase()],
        id === focal ? '#ffb781' : '#142a43', id === focal ? 4 : 2);
      ctx.font = 'bold ' + Math.max(19, 9.5 * width / Math.max(canvas.clientWidth, 280)) + 'px Source Sans, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillStyle = '#13283f';
      ctx.fillText(id, x, y);
    }
    for (const [id,piece] of Object.entries(snapshot.pieces)) {
      if (piece.holder && !snapshot.robots[piece.holder]) continue;
      const location = piece.holder
        ? center(snapshot.robots[piece.holder].parts.BUMPERS.plan)
        : piece.at;
      if (!location) continue;
      const [x, y] = view(location);
      ctx.beginPath();
      if (piece.holder) ctx.arc(x + 11, y - 12, 4.5, 0, Math.PI * 2);
      else ctx.arc(x, y, piece.at[2] > .2 ? 5.5 : 3.3, 0, Math.PI * 2);
      if (staged.has(id)) {
        ctx.strokeStyle = '#f4d476';
        ctx.lineWidth = 1.4;
        ctx.stroke();
      } else {
        ctx.fillStyle = '#f4d476';
        ctx.fill();
      }
    }
  };
}

function framePlan(length, width, [left, right]) {
  const x = length / 2;
  const y = width / 2;
  const a = Math.min(length, width) * left;
  const b = Math.min(length, width) * right;
  return [[-x + b, -y], [x, -y], [x, y], [-x + a, y], [-x, y - a], [-x, -y + b]];
}

export function drawEnvelope(canvas, candidate, yaw, band) {
  const ctx = canvas.getContext('2d');
  const { width, height } = canvas;
  const { body, inputs, outputs } = candidate;
  const length = body.frameLengthIn.value;
  const breadth = body.frameWidthIn.value;
  const bumper = body.bumperIn.value;
  const stowed = body.stowedHeightIn.value;
  const top = body.maxHeightIn.value;
  const corners = body.frameProfile.shortSideFractions;
  const bumperRange = band.map(value => value / .0254);
  const angle = Math.PI / 180 * yaw;
  const horizontal = [Math.cos(angle), Math.sin(angle)];
  const fromCamera = [-horizontal[1], horizontal[0]];
  const view = ([x, y, z = 0]) => [
    width / 2 + (x * horizontal[0] + y * horizontal[1]) * 10,
    height * .65 + (x * fromCamera[0] + y * fromCamera[1]) * 4.2 - z * 5,
  ];
  function prism(plan, low, high, cap, wall, edge) {
    for (const [i, a] of plan.entries()) {
      const b = plan[(i + 1) % plan.length];
      if ((b[1] - a[1]) * fromCamera[0] - (b[0] - a[0]) * fromCamera[1] < 0) continue;
      polygon(ctx, [[...a, low], [...b, low], [...b, high], [...a, high]].map(view), wall, edge, 2);
    }
    polygon(ctx, plan.map(p => view([...p, high])), cap, edge, 2);
  }
  ctx.fillStyle = '#142a47';
  ctx.fillRect(0, 0, width, height);
  const ground = [[-22, -22], [22, -22], [22, 22], [-22, 22]];
  polygon(ctx, ground.map(view), '#1d3b59', '#6385a1', 2);
  for (const pos of [-16, -8, 0, 8, 16]) {
    line(ctx, [[-22, pos], [22, pos]].map(view), '#365371');
    line(ctx, [[pos, -22], [pos, 22]].map(view), '#365371');
  }
  const plan = framePlan(length, breadth, corners);
  const outer = framePlan(length + 2 * bumper, breadth + 2 * bumper, corners);
  prism(outer, ...bumperRange, '#2879ba', '#215784', '#91cafa');
  prism(plan, bumperRange[1], stowed, '#8fabbf', '#496987', '#adc7db');
  ctx.setLineDash([5, 4]);
  polygon(ctx, plan.map(p => view([...p, top])), null, '#d1e5f2', 2);
  ctx.setLineDash([]);

  for (const [port, z, name, color] of [
    [inputs[0], (inputs[0].acquireHeightIn.min + inputs[0].acquireHeightIn.max) / 2, 'INTAKE', '#90e2c4'],
    [outputs[0], outputs[0].ranged.releaseHeightIn.value, 'RELEASE', '#ffb781'],
  ]) {
    const sign = port.face === 'front' ? 1 : -1;
    const behind = sign * fromCamera[0] < 0;
    const point = view([sign * (length / 2 + bumper), 0, z]);
    const label = view([sign * (length / 2 + 10), 0, z + 5]);
    if (behind) ctx.setLineDash([5, 4]);
    line(ctx, [point, label], color, 2);
    ctx.setLineDash([]);
    ctx.beginPath();
    ctx.arc(...point, 7, 0, Math.PI * 2);
    if (behind) {
      ctx.strokeStyle = color;
      ctx.lineWidth = 2;
      ctx.stroke();
    } else {
      ctx.fillStyle = color;
      ctx.fill();
    }
    ctx.textAlign = label[0] < width / 2 ? 'right' : 'left';
    ctx.textBaseline = 'middle';
    ctx.font = 'bold 22px Barlow Condensed, sans-serif';
    const shift = label[0] < width / 2 ? -4 : 4;
    ctx.fillText(name, Math.min(width - 81, Math.max(81, label[0] + shift)), label[1]);
  }
}
