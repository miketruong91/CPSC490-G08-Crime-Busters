# Sprint 4 review — Crime Busters

Working notes for the December 7 checkpoint. This entry records Mike Truong’s Goal 2 evidence through December 2. Team velocity and the final carry-over decisions will be determined at the sprint boundary.

## Goal 2 progress

Users can select a circular area of the Flask map and see how the selected records are distributed by reported type. The unit counted is a source record. Two records at one location share a marker and still contribute twice to the total. The chart includes records with a missing type under **Unclassified**. The [demo instructions](../../prototype/README.md) and [chart guide](../crime-statistics-visualization.md) describe how to reproduce the selection.

| Mike’s contribution | Evidence through December 2 |
|---|---|
| Proposal | Three merged writing PRs expanded the Goal 2 design, introduction and Preview plan: [#102](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/102), [#106](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/106) and [#108](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/108). |
| Prototype | Three merged implementation PRs added standardized date/hour counts, circular-area summaries and a category chart: [#103](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/103), [#104](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/104) and [#109](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/109). |
| Accepted Goal 2 stories | Two closed stories cover selected-area analysis and presentation: [#15](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/15) and [#16](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/16). Mike confirmed in the November 29 demo that Anaheim’s per-type counts added up, the total stayed equal or increased from one to two miles at the same center, and the chart updated when he selected a type. [Manual verification in #20](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/20) |

## Feedback and response

| Instructor feedback | What we checked and what remains |
|---|---|
| Make the chart browser test visible in CI. | The Prototype job runs pytest. Three tests in [test_app.py](../../prototype/test_app.py) load [chart_browser.js](../../prototype/tests/chart_browser.js) in headless Chrome with responses from a Flask/SQLite fixture. They check category counts and scale, radius membership, and filter or clear transitions. An absent browser fails the job on GitHub Actions. The November 29 [prototype job](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/actions/runs/46346906443/job/141611214505) reported 107 tests and 15 subtests passed for the full suite. The workflow change under [#113](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/113) makes the individual test names and results visible in the same run. |
| Demonstrate combined filters with markers and counts in agreement. | The [December 2 filter branch](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/ca9d56b4b9dbe7a893e70764f0ae0f290762ffc2/prototype/templates/index.html) adds the controls for [#29](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/29). An isolated check exercised its JavaScript handlers with two synthetic Anaheim records, dated September 18 and 25. An inverted range blocked Apply and Clear reset the inputs. Applying September 18 alone with a location and time period still returned both IDs. In radius mode the request contained only center, distance, city and type. Data integration is tracked in [#30](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/30) and refreshing the map in [#31](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/31). The check used DOM and transport stand-ins. A full Flask/Leaflet browser run remains due when the integration is available. |
| Verify author revision of the proposal. | The Preview included the introduction and an independent review. Mike confirmed that he had not revised its wording himself before the merge. [#105](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/105) remains open for his own Final revision and subsequent review. |

For the integrated demo, use known records on different dates and at different times in one city. Apply a radius and a date range that admits exactly one of the records. Compare the returned ID, popup, total and chart count. Narrow the filter to an empty result and verify that the previous markers and bars disappear. Clear the filters and compare against the initial selection. This check is pending the combined implementation.

ChatGPT (OpenAI) drafted this evidence summary and the CI reporting change, inspected the linked records and ran the isolated filter-handler check. The manual demo observations are Mike’s.
