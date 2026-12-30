---
icon: map-pinned
---

# City Template

<reveal label="How to use this template">

<steps>
<step title="Copy the files">
Copy this file to `mds/travel/cities/CityName.md`, and `images/_template-regions.svg` to `images/cityname-regions.svg`. Change the title, the image path and the map address to match.
</step>
<step title="Draw the region map first">
Draw each area in its true position, use as many areas as the city needs, and leave uncovered land blank. Label areas with real place names, not their function; the colour already shows the function. Base each shape on the area's real outline (OpenStreetMap has boundaries for most neighbourhoods), smoothed and enlarged until it nearly meets its neighbours, and keep the OpenStreetMap credit on the map. The script in `utils/city-map/` does this from a short settings file; its README explains the format. Number the regions: every section below refers to these numbers, so a reader can place an area without knowing the city.
</step>
<step title="Replace every placeholder">
Placeholders are in [square brackets]. Give the reason for each entry, not only the name. If a section does not apply, say so in one line; an empty section looks like missing research.
</step>
<step title="Date what changes">
Prices, metro lines, closing times and safety conditions go out of date. Record when they were checked.
</step>
<step title="Add the page to the site">
Add an entry under Travel > Cities in `index.yaml`, then delete this block.
</step>
</steps>

Leave out sightseeing lists, restaurant picks, itineraries and long history. The page explains how the city works, not what to visit.

</reveal>

## At a Glance

- **Known for:** [what the city is mainly associated with]
- **Size:** [metro population], [rank or comparison with a familiar city]
- **Economy:** [two or three main industries]
- **Why it is laid out this way:** [the river, coast, hills, old walled city, cantonment, port or IT corridor that shaped its growth]

*Details last checked: [Month Year]*

## Maps

### Region map

![Map of Delhi with 22 numbered, named areas on both sides of the Yamuna river](images/_template-regions.svg)

This example shows Delhi. No area is marked as one to avoid, because that needs a source; see [Areas to avoid](#areas-to-avoid). Blank land inside the dashed boundary is not covered.

This map is schematic: positions are roughly right, but shapes are simplified and enlarged, so they are not official boundaries. Each colour shows a region's main character, though most regions are mixed.

### Street map

<embed src="map:City Name, State, India" title="Street map of the city" />

## Regions

### Key regions

The numbers match the region map. Use one row for each region on it.

| No. | Region | Main areas | Character |
|----|--------|------------|-----------|
| 1 | [Region] | [Areas] | [What it is and why it matters] |
| 2 | [Region] | [Areas] | [Character] |
| 3 | [Region] | [Areas] | [Character] |
| 4 | [Region] | [Areas] | [Character] |
| 5 | [Region] | [Areas] | [Character] |
| 6 | [Region] | [Areas] | [Character] |
| 7 | [Region] | [Areas] | [Character] |
| 8 | [Region] | [Areas] | [Character] |

### Business and job districts

- **[Area]** (region [no.]): [main industries or employers, and the effect on traffic and rents]

### Club and cafe districts

- **[Area]** (region [no.]): [clubs, bars or cafes; the usual crowd; price level]

**Rules:** closing time [time]; legal drinking age [age]; [dry days or other local restrictions].

### Festivals, concerts and conventions

- **[Venue or area]** (region [no.]): [type of event, time of year, effect on traffic and hotel prices]

### Government and military areas

- **[Area]** (region [no.]): [what is there; limits on entry, photography or through traffic]

### Upscale residential areas

- **[Area]** (region [no.]): [why it is expensive: location, green space, plot sizes, old wealth or new development]

### Areas to avoid

| Area | Region | When | Reason | Basis |
|------|----|------|--------|-------|
| [Area] | [no.] | <pill orange>After dark</pill> | [Specific risk, such as snatching or poor lighting] | [Police data, news reports or residents' accounts] |
| [Area] | [no.] | <pill red>At all times</pill> | [Specific risk] | [Basis] |

**Common scams:** [how each one works and where it happens]

## Airports, Stations and Bus Terminals

| Type | Name (code) | Region | Distance to centre | Getting into the city |
|------|-------------|----|------|-----------------------|
| Airport | [Name] ([code]) | [no.] | [km] | [Options, with time and cost] |
| Train station | [Name] ([code]) | [no.] | [km] | [Options; which routes use this station] |
| Bus terminal | [Name] | [no.] | [km] | [Options; which destinations it serves] |

## Getting Around

Listed from most to least useful for a visitor.

1. **[Mode]:** [what it covers, when it is the best choice, its main limitation]
2. **[Mode]:** [coverage, best use, limitation]
3. **[Mode]:** [coverage, best use, limitation]

**Peak hours:** [morning range] and [evening range]. [The worst corridors and the reason for them.]

| Journey | Distance | Off-peak | Peak |
|---------|----------|----------|------|
| Airport to centre | [km] | [min] | [min] |
| [Region] to [Region] | [km] | [min] | [min] |
| [Region] to [Region] | [km] | [min] | [min] |

## Where to Book Hotels

The right area depends on the purpose of the trip, because crossing the city at peak hours can cost more time than a cheaper room is worth.

| Purpose | Area | Region | Why | Trade-off |
|---------|------|----|-----|-----------|
| First visit | [Area] | [no.] | [Reason] | [Drawback] |
| Work | [Area] | [no.] | [Reason] | [Drawback] |
| Nightlife | [Area] | [no.] | [Reason] | [Drawback] |
| Early flight or train | [Area] | [no.] | [Reason] | [Drawback] |
| Low budget | [Area] | [no.] | [Reason] | [Drawback] |

## Typical Costs

Use the same items for every city so that the pages can be compared.

| Item | Typical range |
|------|---------------|
| Mid-range hotel, one night | ₹[low]–[high] |
| Budget hotel or hostel bed, one night | ₹[low]–[high] |
| Casual restaurant meal, one person | ₹[low]–[high] |
| 10 km cab ride, off-peak | ₹[low]–[high] |

## Climate and When to Go

| Season | Months | Temperature | Conditions |
|--------|--------|-------------|------------|
| [Winter] | [Months] | [low]–[high] °C | [Fog, air quality] |
| [Summer] | [Months] | [low]–[high] °C | [Extreme heat, humidity] |
| [Monsoon] | [Months] | [low]–[high] °C | [Rainfall, areas that flood] |

**Best months:** [months], because [reason]. **Avoid:** [months], because [reason].

## Languages

[Main language], [second language]. English: [widely, partly or rarely understood].
