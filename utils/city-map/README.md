# City region maps

Builds the schematic region map (SVG) used on the pages in `mds/travel/cities/`. Shapes come from OpenStreetMap outlines, then get smoothed and enlarged into the space around them.

```bash
pip install shapely
python utils/city-map/build_city_map.py utils/city-map/cities/delhi.json mds/travel/cities/images/delhi-regions.svg
```

The first run downloads the outlines and caches them in `temp/city-map/`, which git ignores. Add `--refresh` to download them again. The script reports labels that do not fit and areas that overlap.

## Adding a city

Copy `cities/delhi.json` and change it. Coordinates are `[latitude, longitude]`; distances are in km.

| Key | Meaning |
|-----|---------|
| `bounds` | Edges of the map in degrees |
| `boundary` | OpenStreetMap relation id of the city's outline; leave out if there is none |
| `rivers` | River names as tagged in OpenStreetMap (`name` or `name:en`); leave out if there are none |
| `coast` | `true` to draw the sea and tidal creeks from the mapped coastline |
| `lakes` | Ids of lakes to draw |
| `railways` | Main railway lines to draw. Each is a list of `[lat, lon]` points, such as stations, that the line passes through; the script follows the mapped tracks between them. Start a branch at its junction, and list it after the line it joins |
| `station` | Position of the main train station |
| `texts` | Extra labels; `class` is `state` or `water-name` |
| `legend` | Optional replacement text for a type in the key |
| `areas` | The numbered areas, in order |

Each area has a `label` (one string per line), a `type`, and a shape from one or more of `osm` (relation ids as numbers, way ids as `"W123"`), `ellipses` (`[lat, lon, radius x, radius y]`) and `polygon` (a list of points). `grow` is how far, in km, it may expand into empty land (default 1).

Optional keys for an area:

- `label_at`: `[lat, lon]` for the name, when the area is too small to hold it. The number stays inside and a line joins the two.
- `first`: `true` to let the area keep its land where outlines overlap. Otherwise the smaller area wins.
- `smooth`: how strongly narrow parts are rounded off (default 7). Use 3 or 4 to keep a thin peninsula.

Types: `centre`, `business`, `nightlife`, `events`, `government`, `upscale`, `mixed`, `avoid`, `airport`, `park`.

To find an id, search for the area on [openstreetmap.org](https://www.openstreetmap.org) and open the result marked "Relation" or "Way"; the id is in the address. Where no outline exists, put an ellipse of about 0.7–1 km around each neighbourhood in the area: they merge, then grow until they meet the next area (see `cities/pune.json`).

Keep the OpenStreetMap credit on the map. Its licence (ODbL) requires it.
