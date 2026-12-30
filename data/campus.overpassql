
[out:json][timeout:60];
rel(15055958); map_to_area -> .vgu;
(
  way(1590596715);
  way(1316619212);
  rel(16122625);
  nwr["building"](area.vgu);
  nwr["building"][!"name"](area.vgu);
  nwr["fixme"](area.vgu);
  nwr["landuse"](area.vgu);
  nwr["power"](area.vgu);
  way["highway"~"footway|path"][!"covered"](area.vgu);
  way["highway"~"footway|path"](area.vgu);
  way["highway"](area.vgu);
);
out geom;