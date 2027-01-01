import matplotlib.pyplot as plt
import networkx as nwx
import osmnx as ox

from data import (
    G,
    G_proj,
    amenities,
    building,
    buildings,
    gates,
    node,
    pitches,
    plant,
    platforms,
)

# default status for cover is no
for u, v, k, data in G.edges(keys=True, data=True):
    data.setdefault("covered", "no")

# distinguish coverity by colour
edge_colors = [
    "green" if data.get("covered", "no") == "yes" else "grey"
    for u, v, k, data in G.edges(keys=True, data=True)
]

# plot_graph returns matplotlib fig and ax so we can overlay buildings polygon
fig, ax = ox.plot_graph(
    G_proj,
    node_size=10,
    edge_linewidth=2,
    bgcolor="white",
    node_color="red",
    edge_color=edge_colors,
    show=False,
    close=False,
)

# Show a representative point inside the building
point = building.geometry.representative_point().iloc[0]
ax.scatter(
    point.x,
    point.y,
    color="purple",
    s=50,
    zorder=5,
    label="Building representative point",
)

# Highlight the selected building
building.plot(ax=ax, facecolor="orange", edgecolor="black", zorder=3)

ax.scatter(
    node["x"],
    node["y"],
    color="blue",
    marker="*",
    s=140,
    zorder=6,
    label="Routing destination",
)

buildings.plot(
    ax=ax,
    facecolor="lightblue",
    edgecolor=edge_colors,
    linewidth=0.5,
    alpha=0.6,
    zorder=0,
)

pitches.plot(
    ax=ax,
    column="sport",
    categorical=True,
    legend=True,
    cmap="tab10",
    edgecolor="black",
    linewidth=0.5,
    alpha=0.7,
    zorder=1,
    missing_kwds={"color": "lightgray", "label": "no sport tag"},
)

platforms.plot(ax=ax, zorder=3, color="navy")

gates.plot(ax=ax, zorder=3, color="orange")
amenities.plot(ax=ax, zorder=4, color="lime")
plant.plot(ax=ax, zorder=1, color="grey")

ax.plot(
    [point.x, node["x"]],
    [point.y, node["y"]],
    color="black",
    linestyle="--",
    linewidth=1,
    zorder=4,
)

ax.legend()
plt.show()
