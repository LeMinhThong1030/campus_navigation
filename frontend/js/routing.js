<<<<<<< Updated upstream
let routeLayers = [];

function requestRoute(start, end, accessible) {}

function requestAlternatives(start, end, accessible) {}

function drawRoute(route, isMain) {}

function clearRoutes() {}

function showEta(seconds, distance) {}

function showWeather(weather) {}

function isOffRoute(lat, lng, route) {}

function recalculateRoute(lat, lng) {}
=======
// Backend (demo branch):
//   GET /route?start=<node_id>&end=<node_id>&is_raining=<bool>&rain_mm=<number>
//   -> { "coordinates": [[lat, lng], ...], "path": [...], "total_weight": n }
// total_weight includes penalties, so distance is measured from the coordinates.
const WALKING_SPEED = 1.4; // metres per second, same as the main branch's geo.py
const RAIN_WALKING_SPEED = 1.2;
let routeLayers = [];
let latestRequest = 0;

// Id of the walkway point closest to a GPS position
function nearestNode(map, point, places) {
  return places.reduce((best, p) => (map.distance(point, p) < map.distance(point, best) ? p : best)).node_id;
}

async function requestRoute(map, start, end, places, covered, rainMm) {
  const id = ++latestRequest;
  const query = new URLSearchParams({
    start: start.node_id ?? nearestNode(map, start, places),
    end: end.node_id ?? nearestNode(map, end, places),
    is_raining: covered,
    rain_mm: covered ? rainMm : 0,
  });
  let data;
  setBusy(true);
  try {
    data = await apiRequest("GET", `/route?${query}`);
  } catch (error) {
    if (id !== latestRequest) return;
    setBusy(false);
    clearRoutes();
    return showMessage(
      error.status === 404 ? "No route found between these places." : "Can't reach the route server.",
      "error"
    );
  }
  if (id !== latestRequest) return; // a newer request replaced this one
  setBusy(false);
  const path = data.coordinates;
  let distance = 0;
  for (let i = 1; i < path.length; i++) {
    distance += map.distance(path[i - 1], path[i]);
  }
  drawRoute(map, path);
  showEta(distance, distance / (covered ? RAIN_WALKING_SPEED : WALKING_SPEED), covered);
}

function drawRoute(map, path) {
  removeRouteLayers();
  const line = L.polyline(path, {
    color: "#f28c28",
    weight: 7,
  }).addTo(map);
  routeLayers.push(line);
  for (const [point, letter] of [[path[0], "A"], [path[path.length - 1], "B"]]) {
    const icon = L.divIcon({ className: `pin pin-${letter}`, html: letter, iconSize: [30, 30], iconAnchor: [15, 15] });
    routeLayers.push(L.marker(point, { icon, zIndexOffset: 1000 }).addTo(map));
  }
  document.body.classList.add("compact"); // shrinks the search panel on phones
  // Leave room for the search panel and the route card
  const phone = window.innerWidth <= 600;
  map.fitBounds(line.getBounds(), {
    paddingTopLeft: [phone ? 30 : 380, phone ? document.getElementById("search").offsetHeight + 30 : 30],
    paddingBottomRight: [30, 140],
    maxZoom: 18,
  });
}

function showEta(distance, seconds, covered) {
  document.getElementById("eta").textContent =
    `${Math.round(distance)} m, about ${Math.max(1, Math.round(seconds / 60))} min`;
  document.getElementById("note").textContent = covered
    ? "Walking route, favouring covered paths"
    : "Walking route";
  document.getElementById("route").hidden = false;
  document.body.classList.add("has-route");
}

function removeRouteLayers() {
  routeLayers.forEach((layer) => layer.remove());
  routeLayers = [];
}

function setBusy(busy) {
  const button = document.getElementById("go");
  button.disabled = busy;
  button.textContent = busy ? "Finding route..." : "Show route";
}

function clearRoutes() {
  latestRequest++;
  setBusy(false);
  document.body.classList.remove("compact");
  removeRouteLayers();
  document.getElementById("route").hidden = true;
  document.body.classList.remove("has-route");
}
>>>>>>> Stashed changes
