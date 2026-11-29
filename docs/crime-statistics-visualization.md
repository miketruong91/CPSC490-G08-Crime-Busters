# Selected-area statistics on the Flask map

Goal #14 · Objective #16 · Implementation [#19](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/19) · Chart follow-up [#20](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/20).

## Try an area

Start the Flask application using the [prototype instructions](../prototype/README.md). Pan the map to the area of interest. Under **Selected area statistics**, enter a radius in miles and choose **Analyze around map center**. The circle marks the area used for the current selection. Pan and apply again to choose another center. Applying a new city or reported-type filter keeps the selected center and radius. **Clear area** returns to the map with the current city and type filters.

The total counts source records. Two calls at one block can share a marker and both contribute to the total. The table includes an **Unclassified** row when records lack a reported type. An empty selection clears the table and displays a message. Source coverage above the map reports city-wide availability, including records awaiting coordinates. The area analysis runs with Flask; the standalone HTML snapshot supports browsing its saved markers and filters.

## Selection and verification

The map request supplies latitude, longitude and a nonnegative radius in miles to the existing [area filter](../prototype/area_filter.py). The server applies the active city and type filters and passes the resulting records to the [frequency module](../prototype/crime_frequency.py). It returns the same records for the map, the total and the counts by reported type. Records with approximate coordinates are evaluated at their stored positions.

The SQLite fixture in [the Flask tests](../prototype/test_app.py) puts two calls at the center, one without a reported type, and a third mapped call farther away. A zero-mile selection returns both calls at the center. Increasing the radius to two miles includes the third. Combined city and type filters exercise a single unclassified result and an empty result. Requests with an incomplete center, invalid latitude or invalid radius return HTTP 400.

Run the focused checks from the repository root:

```sh
python -m pytest -q prototype/test_app.py prototype/test_area_filter.py prototype/test_crime_frequency.py
```
