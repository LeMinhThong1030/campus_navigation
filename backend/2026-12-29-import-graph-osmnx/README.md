# Network error when using osmnx to make graph
## TL;DR

## Context
I'm trying to switch from manually implement and process the geojson data to using features from osmnx. 
``` python
import osmnx as ox

G = ox.graph_from_place("Vietnamese-German University", network_type="walk")
nodes, edges = ox.graph_to_gdfs(G)
```
## What i expect
A basic graph with nodes and edges with an outline of Vietnamese-German university. 

## What actually happened
```bash
$ python3 processgeojsonrewrite.py
Traceback (most recent call last):
  File "/home/le-minh-thong/Documents/embedded-linux-lab/projects/campus_navigation/.venv/lib/python3.14/site-packages/urllib3/connection.py", line 252, in _new_conn
    sock = connection.create_connection(
        (self._dns_host, self.port),
    ...<2 lines>...
        socket_options=self.socket_options,
    )
  File "/home/le-minh-thong/Documents/embedded-linux-lab/projects/campus_navigation/.venv/lib/python3.14/site-packages/urllib3/util/connection.py", line 60, in create_connection
    for res in socket.getaddrinfo(host, port, family, socket.SOCK_STREAM):
               ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/socket.py", line 983, in getaddrinfo
    for res in _socket.getaddrinfo(host, port, family, type, proto, flags):
               ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
socket.gaierror: [Errno -2] Name or service not known
...
requests.exceptions.ConnectionError: HTTPSConnectionPool(host='nominatim.openstreetmap.org', port=443): Max retries exceeded with url: /search?format=json&polygon_geojson=1&dedupe=0&limit=50&q=Vietnamese-German+University (Caused by NameResolutionError("HTTPSConnection(host='nominatim.openstreetmap.org', port=443): Failed to resolve 'nominatim.openstreetmap.org' ([Errno -2] Name or service not known)"))
```
## Root cause
The computer can't look up the OSM's server addresses. Important line:
`Name or service not known` means the DNS lookup failed.

My provider's DNS (VNPT) isn't answering to openstreetmap.org addresses. I can either:
1. Skip Nominatim
2. use a public DNS server
## Fix
In Settings->Wifi->current network settings-> IPv4 and IPv6 
Turn off automatic DNS and instead fill in those fields respectively:
1.1.1.1, 8.8.8.8
2606:4700:4700::1111, 2001:4860:4860::8888
-> Apply turn off Wifi and on again, new settings take effect

Check:
```bash
$ getent hosts nominatim.openstreetsmap.org

2a04:4e42::347  dualstack.n.sni.global.fastly.net nominatim.openstreetmap.org
2a04:4e42:200::347 dualstack.n.sni.global.fastly.net nominatim.openstreetmap.org
2a04:4e42:400::347 dualstack.n.sni.global.fastly.net nominatim.openstreetmap.org
2a04:4e42:600::347 dualstack.n.sni.global.fastly.net nominatim.openstreetmap.org
```
## Lessons
Last lines says ConnectionError and later says socket.gaierror: [errno -2] Name or service not known. -> means DNS, not the server

test my dns resolve with getent and other dns with nslookup, and see other sites resolved, 1.1.1.1 resolved.

Know which servers osmnx depends on:
- graph_from_place -> Nominatim and overpass
- graph_from_bbox -> overpass only
## References
https://urllib3.readthedocs.io/en/2.2.2/reference/urllib3.exceptions.html
