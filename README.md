# VGU Campus Navigation Webapp
## Introduction
A simple webapp for navigation within the Vietnamese-German University in Ben Cat, Vietnam.

This is a first-year student project for the course Exploring Computer Science, lectured by Dr. Vuong Quoc Bao. This is an open-ended assignment for the end of phase 2, the topic is chosen unanimously among the group members.
## Philosophy
The group decided to broaden the scope of the product, it will be more feature-rich if compared to CS beginners' projects 4-5 years ago, because AI tools are now part of the field. This, however, will not hinder the learning process of newcomers, as the bar will be set higher for each individual.

AI will be used as a tutoring tool primarily, each member has a duty to understand their code thoroughly, and answer tricky questions such as design choices, security as well as legal (privacy, data licensing) considerations during the building process. Team work is split accordingly:

| Member             | Role                         | Area                                        |
| ------------------ | ---------------------------- | ------------------------------------------- |
| Tran Tan Phat      | Front-end                    | Map, search, layout, shared styles          |
| Tran Ky Nam        | Back-end main                | Accounts, friends, live location            |
| Le Minh Thong      | Back-end support + presenter | Login/friends screens, server, presenter #1 |
| Huynh Huu Triet    | Back-end main                | Map data, routing algorithms                |
| Nguyen Le Anh Tien | Back-end support + presenter | Distance/ETA, route screens, presenter #2   |
The two presenters will not just have the responsibilities to present their parts, they also have to do pair-programming with their respective back-end programmers to better understand the system. The goal is to give every one opportunities to learn what is relevant to their majors.
## Planned Features
> 🚧 This project is in early development. Features are grouped by priority and will be ticked off as they are completed.
### Must have (core)

**Map and search**: *Front-end*
- [ ] Interactive campus map built on OpenStreetMap data
- [ ] Building markers with name popups
- [ ] Location search with suggestions
- [ ] Phone-friendly layout

**Route planning**: *Back-end group Triet and Tien*
- [ ] Shortest walking route between two buildings (Dijkstra's algorithm)
- [ ] Route distance and estimated walking time (ETA)
- [ ] Accessible routes that avoid steps

**Accounts and location sharing**: *Back-end group Nam and Thong*
- [ ] User registration and login
- [ ] Add friends by username
- [ ] Share your live location with friends (only once you have both added each other)

### Should have

- [ ] Location details panel: description, photo, opening hours (*Front-end*)
- [ ] Search history (*Front-end*)
- [ ] Favorite locations (*Back-end group N+T*)
- [ ] Alternative routes (*Back-end group T+T*)
- [ ] Weather-aware routing: avoids steps and unpaved paths when it rains (*Back-end group T+T*)

### Could have (stretch goals)

- [ ] Automatic route recalculation when you go off course (*Back-end group T+T*)
- [ ] Install to phone home screen as a web app (PWA) (*Front-end*)
- [ ] Instant location updates via WebSockets (*Back-end group N+T*)
- [ ] Send your route to a friend (*Back-end groups(both)*)
- [ ] Covered-walkway routing on rainy days, after tagging covered paths in OpenStreetMap (*Back-end group T+T*)

### Not planned

- Native iOS/Android apps (the web app runs in the phone's browser instead)
- Indoor navigation inside buildings
- Background location tracking while the phone is locked (browsers don't allow it)
## Members
- Le Minh Thong
- Nguyen Le Anh Tien
- Tran Tan Phat
- Tran Ky Nam
- Huynh Huu Triet

## Acknowledgements
- **Map data:** © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, available under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/). Campus data was exported with [Overpass Turbo](https://overpass-turbo.eu/).
- **Map display:** [Leaflet](https://leafletjs.com/) (BSD 2-Clause License).
- **Weather data:** [Open-Meteo](https://open-meteo.com/) (CC BY 4.0), if the weather-aware routing feature is completed.
- **Course:** Exploring Computer Science, lectured by Dr. Vuong Quoc Bao, Vietnamese-German University..