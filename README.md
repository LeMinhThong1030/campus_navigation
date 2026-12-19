# VGU Campus Navigation Webapp
## Introduction
A simple webapp for navigation within the Vietnamese-German University in Ben Cat, Vietnam.

This is a first-year student project for the course Exploring Computer Science, lectured by Dr. Vuong Quoc Bao. This is an open-ended assignment for the end of phase 2, the topic is chosen unanimously among the group members.
## Planned Features
### Must have (core)

**Map and search**:
- [ ] Interactive campus map built on OpenStreetMap data
- [ ] Building markers with name popups
- [ ] Location search with suggestions
- [ ] Phone-friendly layout

**Route planning**:
- [ ] Campus graph built from OpenStreetMap data (nodes and edges)
- [ ] Shortest walking route between two buildings (Dijkstra's algorithm)
- [ ] Route distance and estimated walking time (ETA)

### Should have

- [ ] Covered-walkway routing on rainy days, using the covered paths tagged in OpenStreetMap (*Person A*)
- [ ] Live weather check (Open-Meteo) that switches to covered routing automatically (*Person A*)
- [ ] Show the user's current GPS position on the map (*Person B*)

### Not planned

- User accounts, friends and live location sharing (dropped after the team was reduced to 2 members)
- Native iOS/Android apps (the web app runs in the phone's browser instead)
- Indoor navigation inside buildings
- Background location tracking while the phone is locked (browsers don't allow it)
## Members
- Le Minh Thong
- Huynh Huu Triet

## Acknowledgements
- **Map data:** © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, available under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/). Campus data was exported with [Overpass Turbo](https://overpass-turbo.eu/).
- **Map display:** [Leaflet](https://leafletjs.com/) (BSD 2-Clause License).
- **Weather data:** [Open-Meteo](https://open-meteo.com/) (CC BY 4.0), if the weather-aware routing feature is completed.
- **Course:** Exploring Computer Science, lectured by Dr. Vuong Quoc Bao, Vietnamese-German University..
