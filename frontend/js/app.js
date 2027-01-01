<<<<<<< Updated upstream
let map;

function initMap() {}

function loadLocations() {}

function addBuildingMarkers(locations) {}

function searchLocations(query) {}

function saveSearchHistory(query) {}

function loadSearchHistory() {}

function showDetails(location) {}
=======
const CAMPUS = [11.1075, 106.6135];
const MY_LOCATION = "My location";
const HIDDEN = ["Central Plant", "Solar Pannel Field"]; // not places people walk to
const $ = (id) => document.getElementById(id);

let map;
let places = [];
let position = null;
let positionMarker = null;
let coveredChosenByUser = false;
let rainMm = 0;

function initMap() {
  map = L.map("map", { zoomControl: false }).setView(CAMPUS, 17);
  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
  }).addTo(map);
}

async function loadLocations() {
  try {
    const data = await apiRequest("GET", "/locations");
    places = data.locations.map((p) => ({ ...p, lng: p.lon }));
  } catch {
    return showMessage("Couldn't load buildings. Check the backend is running, then reload.", "error");
  }
  addBuildingMarkers(places);
}

function addBuildingMarkers(locations) {
  const shown = locations.filter((p) => !HIDDEN.includes(p.name));
  for (const place of shown) {
    const label = document.createElement("span");
    label.textContent = place.name;
    L.circleMarker([place.lat, place.lng], {
      radius: 8,
      color: "#ffffff",
      weight: 2,
      fillColor: "#0b4f8a",
      fillOpacity: 1,
    })
      .addTo(map)
      .bindPopup(showDetails(place))
      .bindTooltip(label, { permanent: true, direction: "top", className: "name" });
  }
  map.fitBounds(shown.map((p) => [p.lat, p.lng]), { padding: [30, 30] });
}

// Our own suggestion list, so it looks the same on every phone
function suggest(input) {
  const query = input.value.trim().toLowerCase();
  const exact = places.some((p) => p.name.toLowerCase() === query);
  const names = [MY_LOCATION, ...places.map((p) => p.name).filter((n) => !HIDDEN.includes(n)).sort()]
    .filter((n) => exact || n.toLowerCase().includes(query));
  $("suggestions").replaceChildren(
    ...names.map((name) => {
      const item = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = name;
      button.onclick = () => {
        input.value = name;
        $("suggestions").hidden = true;
        if ($("from").value && $("to").value) submitRoute();
      };
      item.append(button);
      return item;
    })
  );
  input.after($("suggestions"));
  $("suggestions").hidden = !names.length;
}

// Popup content for one building
function showDetails(place) {
  const box = document.createElement("div");
  const name = document.createElement("strong");
  name.textContent = place.name;
  const actions = document.createElement("div");
  actions.className = "popup-actions";
  for (const [label, field] of [["Start here", "from"], ["Go here", "to"]]) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.onclick = () => {
      $(field).value = place.name;
      map.closePopup();
      if ($("from").value && $("to").value) submitRoute();
    };
    actions.append(button);
  }
  box.append(name, actions);
  return box;
}

// Accepts a full name, or a partial one that matches a single building
function findPlace(text) {
  const query = text.trim().toLowerCase();
  if (!query) return null;
  if (query === MY_LOCATION.toLowerCase()) return position;
  const exact = places.find((p) => p.name.toLowerCase() === query);
  if (exact) return exact;
  const matches = places.filter((p) => p.name.toLowerCase().includes(query));
  return matches.length === 1 ? matches[0] : null;
}

function submitRoute() {
  const start = findPlace($("from").value);
  const end = findPlace($("to").value);
  if (!start || !end) {
    const text = !start ? $("from").value : $("to").value;
    const waiting = text.trim().toLowerCase() === MY_LOCATION.toLowerCase();
    clearRoutes();
    return showMessage(
      waiting ? "Tap the My location button first." : "Pick both places from the suggestions.",
      "error"
    );
  }
  if (map.distance(start, end) < 1) return showMessage("Start and destination are the same.", "error");
  document.activeElement.blur(); // close the phone keyboard
  requestRoute(map, start, end, places, $("covered").checked, rainMm);
}

function setLocating(on) {
  $("locate").setAttribute("aria-pressed", on);
  if (on) return;
  stopGps();
  position = null;
  positionMarker?.remove();
  positionMarker = null;
}

onPosition((here) => {
  const first = !position;
  position = { lat: here.lat, lng: here.lng };
  if (!positionMarker) {
    positionMarker = L.circleMarker(position, { radius: 9, color: "#fff", fillColor: "#d9361e", fillOpacity: 1 })
      .addTo(map);
  }
  positionMarker.setLatLng(position);
  if (!first) return;
  if (map.distance(position, CAMPUS) > 1500) {
    showMessage("You seem to be off campus.");
  } else {
    map.setView(position, 18);
    if (!$("from").value) $("from").value = MY_LOCATION;
  }
});

async function showWeather() {
  const url =
    "https://api.open-meteo.com/v1/forecast" +
    `?latitude=${CAMPUS[0]}&longitude=${CAMPUS[1]}&current=temperature_2m,precipitation,rain`;
  try {
    const { current } = await apiRequest("GET", url);
    const raining = current.precipitation > 0;
    rainMm = current.rain;
    $("weather").textContent =
      `${Math.round(current.temperature_2m)}°C, ${raining ? "raining now" : "no rain now"}`;
    $("weather").hidden = false;
    if (raining && !coveredChosenByUser) $("covered").checked = true;
  } catch {
    // Weather is optional; the map works without it
  }
}

$("search").addEventListener("submit", (event) => {
  event.preventDefault();
  submitRoute();
});
$("covered").addEventListener("change", () => {
  coveredChosenByUser = true;
  if (!$("route").hidden) submitRoute();
});
$("swap").addEventListener("click", () => {
  [$("from").value, $("to").value] = [$("to").value, $("from").value];
  if (!$("route").hidden) submitRoute();
});
$("clear").addEventListener("click", () => {
  clearRoutes();
  $("to").value = "";
});
$("locate").addEventListener("click", () => {
  const on = $("locate").getAttribute("aria-pressed") !== "true";
  setLocating(on);
  if (on) {
    startGps((text) => {
      setLocating(false);
      showMessage(text, "error");
    });
  }
});

for (const input of [$("from"), $("to")]) {
  input.addEventListener("focus", () => suggest(input));
  input.addEventListener("input", () => suggest(input));
}
// Close the list on outside taps or when tabbing out of the panel
document.addEventListener("pointerdown", (event) => {
  if (!event.target.closest("#suggestions, #from, #to")) $("suggestions").hidden = true;
});
$("search").addEventListener("focusout", (event) => {
  if (event.relatedTarget && !$("search").contains(event.relatedTarget)) $("suggestions").hidden = true;
});
$("search").addEventListener("keydown", (event) => {
  if (event.key === "Escape" || event.key === "Enter") $("suggestions").hidden = true;
});
$("edit").addEventListener("click", () => document.body.classList.remove("compact"));

initMap();
// Names would overlap when zoomed out
const toggleNames = () => $("map").classList.toggle("far", map.getZoom() < 17);
map.on("zoomend", toggleNames);
loadLocations().then(toggleNames);
showWeather();
>>>>>>> Stashed changes
