// Offline drawing surface. Membership and summary data come from the Flask test client.
const center = {lat: 33.64, lng: -117.91};
const mapView = {
  setView() { return this; },
  getCenter() { return {wrap: () => center}; },
  fitBounds() {}
};
const drawing = {
  addTo() { return this; },
  bindPopup() { return this; },
  on() { return this; },
  clearLayers() {},
  remove() {}
};

const shapes = [];
function trackedShape(kind, position, options = {}) {
  const shape = {
    kind,
    position: {...position},
    options: {...options},
    active: false,
    popup: null,
    addTo() { this.active = true; return this; },
    bindPopup(content) { this.popup = content; return this; },
    on() { return this; },
    remove() { this.active = false; }
  };
  shapes.push(shape);
  return shape;
}
function checkArea(miles) {
  const circles = shapes.filter(s => s.kind === 'circle' && s.active);
  const markers = shapes.filter(s =>
    s.active && s.popup === 'Selected search center');
  if (circles.length !== 1 || markers.length !== 1)
    throw new Error('Expected exactly one boundary and search-center marker');
  const circle = circles[0], marker = markers[0];
  for (const shape of [circle, marker]) {
    if (shape.position.lat !== center.lat || shape.position.lng !== center.lng)
      throw new Error('Search shape does not match the selected map center');
  }
  if (Math.abs(circle.options.radius - miles * 1609.344) > 0.000001)
    throw new Error('Circle radius is not the expected distance in meters');
}

window.L = {
  map: () => mapView,
  tileLayer: () => drawing,
  layerGroup: () => drawing,
  circleMarker: position => trackedShape('marker', position),
  circle: (position, options) => trackedShape('circle', position, options)
};
window.fetch = async function (url) {
  if (!(url in responses)) throw new Error('Unexpected request ' + url);
  return {ok: true, json: async () => responses[url]};
};

window.addEventListener('load', async () => {
  const byId = id => document.getElementById(id);
  const table = byId('area-table');
  const settle = () => new Promise(resolve => setTimeout(resolve, 0));
  const radius = async miles => {
    byId('area-radius').value = miles;
    byId('area-form').requestSubmit();
    await settle();
    checkArea(miles);
  };
  // Each entry records the accessible row label, numeric count, bar value and full scale.
  function bars() {
    if (table.hidden) throw new Error('Chart is hidden');
    return Array.from(table.tBodies[0].rows, row => {
      const meter = row.querySelector('meter');
      return [row.cells[0].textContent, Number(row.cells[1].textContent), meter.value, meter.max];
    });
  }
  const states = {};
  try {
    await settle();
    await radius(0);
    states.at_center = bars();
    await radius(2);
    states.wider = bars();
    const type = byId('crime-type-filter');
    type.value = 'theft';
    type.dispatchEvent(new Event('change'));
    await settle();
    states.filtered = bars();
    await radius(0);
    states.empty = {hidden: table.hidden, bars: table.querySelectorAll('meter').length};
    await radius(2);
    states.restored = bars();
    byId('clear-area').click();
    await settle();
    states.cleared = table.hidden;
    if (shapes.some(s => s.active &&
        (s.kind === 'circle' || s.popup === 'Selected search center')))
      throw new Error('Clear area left a search shape on the map');

    document.body.dataset.chartResults = JSON.stringify(states);
  } catch (error) {
    const message = document.createElement('pre');
    message.textContent = error.message;
    document.body.appendChild(message);
  }
});
