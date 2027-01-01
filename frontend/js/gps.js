const gpsListeners = [];
<<<<<<< Updated upstream

function onPosition(listener) {}

function startGps() {}

function stopGps() {}
=======
let watchId = null;

function onPosition(listener) {
  gpsListeners.push(listener);
}

function startGps(onError) {
  if (!navigator.geolocation) return onError("This browser can't share your location.");
  watchId = navigator.geolocation.watchPosition(
    ({ coords }) =>
      gpsListeners.forEach((listener) =>
        listener({ lat: coords.latitude, lng: coords.longitude, accuracy: coords.accuracy })
      ),
    (error) => {
      stopGps();
      onError(
        error.code === error.PERMISSION_DENIED
          ? "Location is blocked. Allow it in your browser settings."
          : "Can't find your location. Try again outdoors."
      );
    },
    { enableHighAccuracy: true, timeout: 15000 }
  );
}

function stopGps() {
  if (watchId !== null) navigator.geolocation.clearWatch(watchId);
  watchId = null;
}
>>>>>>> Stashed changes
