# Project Proposal — Interactive Crime Map and Database

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 08 — Crime Busters** · Sponsor: independent
Authors: Reyes, Alex (alexreyes1-ctrl), Chavez, Julian (jmbchavez), Truong, Mike (miketruong91), Yonnas, Adonay (Abreezy2)
Repository: https://github.com/miketruong91/CPSC490-G08-Crime-Busters
Date: 2026-10-20

> **This file is the proposal document, not a README.** Its section numbers,
> titles, and guidance are copied from the course Word template, so it
> converts cleanly for Canvas submission. Write continuous academic prose —
> no task lists, no emoji, no repo jargon.
>
> Each section below opens with the template's own guidance in a quote block.
> **Delete the quote blocks and every 〈bracket〉 before submitting.**
>
> **Getting this into the Word template for Canvas.** The template numbers
> its headings **automatically** (a multilevel list: top-level sections at
> level 1, *Related Work* and *Problem Statements* at level 2). The numbers
> typed below exist so the repo copy is readable and checkable — so when you
> move the text into Word, do not end up with both sets.
>
> The reliable route, and the one most teams should use: **open the course
> template and paste your prose section by section**, leaving Word's own
> numbering to do the numbering. Ten minutes, no surprises.
>
> To export from the repository root with Pandoc, use the course reference
> document and Lua filter. Export the issue titles first if Appendix A should
> include them. Keep the generated files local.
>
>     gh issue list --state all --limit 1000 --json number,title > proposal/issues.json
>     pandoc proposal/proposal.md -o proposal/proposal.docx --reference-doc=proposal/reference.docx --lua-filter=proposal/to-word.lua --resource-path=proposal
>
> Open the Word export and check the cover fields, section numbering,
> figures, and Appendix A before submitting.
>
> **Formatting requirements — the submitted Word document is graded against
> these, explicitly:**
>
> - **Cover page: use the template's cover page, unchanged in layout.** Fill
>   in only its fields — project title, group number and name, sponsor,
>   authors, date — and keep the template's own placement, fonts and spacing
>   for it. The header block at the top of this file carries the same fields
>   so the paste is a transcription, not a redesign.
> - **Font: Times New Roman, 11-point.** Body text, headings and captions
>   take their size and style from the template's own styles — do not
>   restyle anything by hand.
> - **Line spacing: 1.5.** **Margins: 1.0 inch** on all four sides.
> - **Section format, numbering and indentation must match the Word template
>   exactly** — the multilevel-list numbering, heading levels, and paragraph
>   indentation are the template's, not yours. If your document's §1.1 looks
>   different from the template's §1.1, fix yours.
> - **Length: the Final Project Proposal Paper (due Sun Dec 20) must exceed
>   50 pages** under exactly this formatting — font, spacing and margins are
>   fixed above precisely so page count means the same thing for every team.
>   The Preview paper (due Sun Nov 29) is the same document part-way; it has
>   no minimum, but it is graded on the same formatting.
>
> A paste into the template inherits all of this automatically **if you paste
> as text and let Word's styles apply** (Home → Paste → *Keep Text Only*, or
> apply the template's styles after pasting). A pandoc conversion with
> `--reference-doc` inherits it too — but verify font, spacing and margins
> afterward rather than assuming.
>
> Either way, keep this Markdown copy current — it is what peer review and CI
> can actually read. If your team writes in Word instead, commit the `.docx`
> here as well.

---

## 0. Abstract

Crime happens everywhere, in every community. Access to crime data can help residents stay aware of and understand what's happening in the community. Although the data may be able to be accessed through specific agencies and departments, that data isn’t always shown in a way that’s easy for the public to visualize. The purpose of this project is to create an interactive application that organizes publicly available crime incident data and allows users to search for and view reported incidents of crime within an area. By showing the data through an interactive map, users can gain a better understanding of reported crime activity in their community. This can help users stay more informed about the crime happening in the areas that matter to them.
Our project has three main objectives. The first is to collect publicly available crime data from all possible and credible sources and organize it in a database. The second is to provide users with statistics and other useful information that can help with identifying possible patterns in crime activity. The third is to integrate an interactive map that allows users to explore incidents within a selected area. The expected outcome is a functional application that combines these three goals into one.
This proposal presents the initial design and development plan for our Crime Busters. The project will focus on creating an interactive application that organizes public crime data and makes the information easier for users to explore and understand. The initial goals and objectives will guide the development of key features, including searching, filtering, and viewing reported crime incidents. These goals will also be organized into epics and user stories to guide the team through future development sprints. As the project progresses, the system will be developed and tested incrementally, allowing the team to improve its functionality based on testing, feedback, and project requirements.

## 1. Introduction

A resident looking up police activity near a library might ask how many burglary reports appeared within a mile of the building and when they occurred. The answer depends first on what the police agency published. A dispatcher can record a burglary alarm before an officer knows what triggered it. An incident report describes a different stage of police work. If a search counts both simply because their descriptions contain the word “burglary,” the resulting number answers a different question from the one the resident asked.

Crime Busters brings together three public samples from Orange County, California. The database holds 19 Costa Mesa burglary-related calls for service, 96 Fullerton calls for service, and 255 Anaheim incident records. The Costa Mesa sample covers one category. The Fullerton sample covers November 23–24, 2026, and the Anaheim sample covers September 18–25, 2026. These differences matter even for a simple comparison. Anaheim contributes the largest number of records to this database, but the cities were observed for different lengths of time and the sources counted different kinds of events. A ranking of the three sample totals would tell a reader little about the relative safety of the cities. The [source evaluation](../docs/source-evaluation.md) documents the two added samples. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

The current Flask application reads the standardized records from SQLite and displays the records with coordinates on a Leaflet map. A reader can filter by city and category, then open a marker to inspect the records at that location. Some points represent a reported block or intersection. Seventeen records have no usable coordinates and stay in the database, where they remain available for checks on the import. Both details affect the library example. A point near the edge of a search circle may represent an approximate location, and a record without a point cannot be placed inside or outside the circle.

On the Flask page a reader can choose the center and radius, narrow the selection by city and category, and see how many records meet those conditions. A time-of-day control is planned. The same selection should supply the map, the total, and the breakdowns. The team can test that claim on a small set of records with known locations and times before interpreting a result from a city sample. The sections below explain what existing tools offer a reader and which three problems the project will evaluate. [[task:#105]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/105)

### 1.1 Related Work

**Costa Mesa and Fullerton.** Costa Mesa's ArcGIS service organizes police calls into layers by category and recent time window [1]. It is a good starting point for a resident who knows which city and category to inspect. It also makes the choice of input explicit for our project. The saved Costa Mesa sample comes from the burglary layer, so a search of that sample could say nothing about how often traffic calls occurred. Fullerton's city-hosted Calls for Service viewer takes the call as its starting point [2]. The team's saved tables include a call identifier, description, reported location and timestamp. The identifiers proved useful when the same call appeared in overlapping tables. Four repeated entries could be removed without guessing whether two similar descriptions referred to the same event. Fullerton's block and intersection descriptions pose a different problem. Before a call can participate in the library search, the project must document how that description became a point and how precise the point is.

**Anaheim Crime.** The independent Anaheim Crime site lets a reader filter incident records, see category totals, and inspect the published location of an individual case [5]. Its snapshot also illustrates the limits of those views. The site identifies the dates its incident feed covers and explains that usable coordinates are absent for these records. The team imported its September incident records separately from the annual statistics presented on the site. Adding an annual total to individual cases would mix two units of observation and distort every subsequent count. The prototype uses documented approximate locations where a match is available and retains the reported location for inspection. The [map coverage notes](../docs/multi-city-map.md) describe which records could be placed. The team obtained the sample through the independent site and has yet to verify it against the upstream city records.

**LexisNexis Community Crime Map.** LexisNexis describes a public service that lets residents browse agency-supplied records on a map or in a grid and subscribe to neighborhood activity reports [4]. Anaheim Police directs residents to this platform and describes a search by radius around a home, school or office, with filters for date and incident type [3]. A resident could already use that search for the library example. The neighborhood report addresses a recurring need that a saved class snapshot cannot meet. Our project draws on the connection between a geographic view and its underlying records. For the library question, our contribution is a reproducible answer for a specified input. A reviewer can load the same saved records, choose a known center and distance, identify the expected record IDs, and check whether the marker details and frequency totals account for those IDs. This also gives the reviewer a way to explain a discrepancy, such as two records sharing one point or a dated record having no published hour.

The four tools answer different parts of the library search. The Census Geocoder estimates a point along a matched address range [6]. A point derived from a reported block therefore carries uncertainty at the edge of a small search circle.

| Tool or source | Strength for this question | Limitation for interpreting a count |
|---|---|---|
| Costa Mesa Police Incidents [1] | The layer identifies the dispatch category and reporting window. | The saved burglary layer cannot answer questions about categories outside it. |
| Fullerton Calls for Service [2] | A call ID and timestamp let us identify repeated listings of the same call. | A block or intersection gives an approximate location. A dispatch label alone cannot establish an offense. |
| Anaheim Crime [5] | Case identifiers and published sample dates make a category total reproducible. | The saved cases lack coordinates and times of day. Only cases with a documented location match can enter a radius count. |
| Community Crime Map [3], [4] | A resident can search around an address, set filters and subscribe to updates. | Repeating a query against a changing feed can return different records. Testing a specific count requires a dated input. |

### 1.2 Problem Statements

**P1 — Preserving what each source counted.** A Fullerton call labelled “ALARM BURGLARY” and an Anaheim burglary incident can look alike in a keyword search. Combining them under one category loses the distinction between a request for service and a recorded incident. Goal 1 addresses this problem through source selection, normalization and storage (Objectives 1.1–1.3). A reviewer can trace a stored row back to its source identifier and original description, check how its category was assigned, and import the same input twice to verify that the second load adds no duplicate records.

**P2 — Interpreting frequencies for a selected area.** A user counting markers by eye would undercount the records on the saved three-city map. Its 353 mapped records occupy 310 distinct locations when grouped by city and coordinates. All 353 have a date, but only 107 have a usable time of day. An hourly breakdown of that full selection can therefore describe 107 records. The other 246 have an unknown hour, and treating them as midnight would create a peak the sources never reported. Goal 2 addresses this problem through frequency calculations and displayed summaries (Objectives 2.1–2.2). For a known selection, the total should match the number of selected record IDs. The counts for known hours plus the number with missing hours should reconcile to that same total. Applying a narrower selection should update each figure together.

**P3 — Determining which records fall inside the search area.** A reader can name a center and radius precisely even when a source gives only a block or intersection. Two people inspecting the same map by eye may also disagree about a point on the edge of the circle. Goal 3 addresses this problem through marker details, combined filters and radius selection (Objectives 3.1–3.3). A reproducible check places records inside, on and outside a known boundary. The expected selection includes the first two, then retains only the records meeting the chosen category and date or time criteria. A reviewer can compare the resulting IDs with the marker details while keeping the source location's precision visible.

## 2. Goals and Objectives

### Goal 1: Establish a reliable and structured crime data foundation for the application.
[[epic:#3]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/3)

Public records are published with different names, formats, and levels of detail. A common format lets the application retrieve records consistently while preserving where they came from and what the source actually reported. Keeping quality flags and location precision also lets later features explain gaps in the data.

- **Objective 1.1:** Collect publicly available crime records containing crime type, location, date, and time, with the data source and minimum record count to be confirmed after reviewing available datasets.
  [[story:#4]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/4)

- **Objective 1.2:** Organize collected crime records into a consistent format for crime type, location, date, and time, verifying that each record meets the documented format or is flagged for correction.
  [[story:#5]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/5)

- **Objective 1.3:** Store standardized crime records in the database and verify that the stored record count and retrieved information match the records loaded.
  [[story:#28]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/28)

### Goal 2: Identify possible crime patterns.
[[epic:#14]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/14)

A list of individual reports makes it hard to see which categories or time periods account for most of the records. Counts and charts will describe the user's current selection and make it possible to compare groups within it. Coverage and missing information affect how those counts should be interpreted.

- **Objective 2.1:** Analyze crime incidents within the selected area by crime type, date, and time, verifying that the frequency counts match manually calculated results from a test dataset.
  [[story:#15]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/15)

- **Objective 2.2:** Provide the total incident count, counts by crime type, and charts summarizing crime activity in the selected area, with displayed values matching the corresponding database query results.
  [[story:#16]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/16)

### Goal 3: Integrate an interactive map that allows users to explore crime incidents within a selected area.
[[epic:#12]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/12)

Users need a way to focus on an area that matters to them and then inspect individual records. A map will combine navigation, marker details, and a visible search boundary with incident filters. The same selection will drive the map and the summaries described in Goal 2.

- **Objective 3.1:** Display crime incidents as interactive map markers showing available crime type, date, and time details, with the response-time target and test dataset size to be confirmed after selecting the dataset.
  [[story:#13]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/13)

- **Objective 3.2:** Allow users to search and filter crime incidents by location, crime type, date range, and time period, verifying that individual and combined filters return the expected records from a test dataset.
  [[story:#21]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/21)

- **Objective 3.3:** Allow users to select a location and adjust a custom search radius, verifying with known test locations that incidents inside or on the boundary are included and incidents outside the radius are excluded.
  [[story:#22]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/22)
  
## 3. Proposed Approaches

The proposed strategy is to build a traceable data-to-map workflow in small, testable increments. For Goal 1, the team will evaluate a public source, validate its fields and limitations, convert records into a consistent format, and verify storage and retrieval. A reviewed local dataset will make demonstrations repeatable while keeping source identity, missing values, and location precision visible. Calls for service will retain that label rather than being presented as confirmed crimes. Source adoption and reuse terms remain open; §4 links the current evaluation and format specification.

For Goal 2, the application will select records within a user-defined area and summarize their frequencies by category, date, and time. These descriptive summaries will help users explore possible patterns in the available records. They will not establish causation or predict individual crimes. The Flask application already uses the area and frequency modules to select stored records and return type counts for a circular search. Date and time controls are a remaining interface task.

For Goal 3, users will explore mapped records, inspect incident details, and narrow results using location, category, date/time, and radius controls. Map results and summaries should use the same selected records so that the two views agree. The team will first connect a small verified dataset to the map, then add and test the remaining interactions incrementally. The implementation stack and component boundaries are detailed in §4.

Possible alternatives include requesting live provider data on every search or importing a reviewed snapshot before querying locally. Live requests could provide newer data but depend on provider availability, update frequency, and access terms that have not been verified. Local snapshots support repeatable testing, but their age and coverage must be disclosed. The latter is the proposed initial approach, subject to source approval. Similarly, descriptive counts are a smaller, more explainable starting point than predictive modeling, whose data and evaluation requirements have not been established. These are proposal trade-offs for team review, not a record of completed experiments or undocumented team decisions.

## 4. Required Environment, Resources, and Planned Activities

The Crime Busters project requires access to publicly available incident records, a development environment for data processing and testing, a database for storing standardized records, and a web-based map interface. The team will use its shared GitHub repository to maintain source code, technical documentation, issues, and pull requests. Development will proceed in small increments so that data ingestion, area filtering, summaries, and map presentation can be verified separately before integration.

### Required environment and resources

The localhost prototype uses Python, Flask, SQLite, and a Leaflet page written in HTML, CSS, and JavaScript. Python normalizes source records and loads SQLite. Flask serves the browser page and retrieves mappable records from the local database. The standalone Python area and frequency modules will support later search and summary integration.

Team members need Python, Git, and a modern browser. The [prototype setup guide](../prototype/README.md) explains how to create a virtual environment, install the pinned Flask dependency, build the demo database, start the app, and run pytest. Setup is tracked in [[task:#83]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/83). SQLite runs without a separate database server. Installing dependencies and loading the demo’s remote Leaflet assets and basemap tiles require network access. Offline behavior and basemap terms for broader use remain open.

Goal 1's [Crime Data Sources](../docs/crime-data-sources.md) documents the inspected Costa Mesa Burglary layer 57 response: 19 historical calls for service, with block-level locations. Final adoption, reuse terms, timezone, and update frequency remain unresolved. [Standardized Crime Data Format](../docs/crime-data-format.md) defines the UTF-8 JSON exchange format, source identifiers, nullable fields, coordinate validation, quality flags, and duplicate handling. The SQLite schema, Costa Mesa layer 57 normalizer, loader, and verification logic are on develop ([PR #73](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/73)). The layer 57 sample supports the repeatable local-snapshot approach in §3. Final dataset adoption and reuse terms still require team confirmation. Unusable coordinates must be excluded from spatial results; missing fields cannot participate in filters that require them. Source values must remain traceable and must not be invented.

### Architecture and system context diagrams

Figure 1 shows the proposed components and localhost boundary. The browser will request pages and submit search criteria to Flask, which will query SQLite and apply filtering/analysis before returning records and summaries. Import and normalization will be a separate preparation step, not a provider request on every user search. The demo uses the read-only incident route described below. Search request parameters and response formats still need design. The authoritative [architecture design and editable Mermaid](../docs/design/architecture.md) explain each exchange and its implementation status.

![Proposed localhost architecture: browser, Flask, SQLite, and a separate import workflow](../docs/design/diagrams/architecture.png)

*Figure 1 — Proposed high-level architecture; arrows describe planned exchanges, not implemented interfaces.*

Figure 2 treats Crime Busters as one system and shows its external actors. A team data maintainer will prepare approved records; a user will explore the application. A possible external basemap dependency remains conditional until a provider is selected. The [system context design and editable Mermaid](../docs/design/system-context.md) define this boundary.

![Proposed system context: user, data maintainer, public data provider, and conditional basemap provider](../docs/design/diagrams/system-context.png)

*Figure 2 — Proposed system context; the conditional basemap arrows do not imply an adopted provider.*

![SQLite entity relationship model showing incidents and their associated quality flags](../docs/design/diagrams/crime-database-er.png)

*Figure 3 — SQLite incident and quality-flag relationships. PK denotes primary key; FK denotes foreign key.*

Each standardized incident can have zero or more quality flags. The model and schema were delivered in [PR #73](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/73). The [editable ER design](../docs/design/crime-database-er.md) provides supporting design notes. [[task:#32]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/32)

The SQLite schema gives each incident an internal integer key and enforces uniqueness on the pair of source and source record ID. The source record ID stays text to preserve leading zeros. Each associated flag uses the incident key and flag name together as its key. Separate nullable date, time, timezone, and coordinate fields let the database preserve incomplete records while downstream filters exclude them when the relevant value is unavailable. The source classification and location precision travel with the record so the application can distinguish a block-level call for service from a precise, confirmed incident.

### Data flow and radius search

The import path validates and normalizes source records before storing accepted records in SQLite. Missing values and conflicting records are handled under format v1. In the proposed search path, the browser passes the user's criteria to Flask. Flask retrieves candidate records from SQLite and sends matching records to Leaflet. This separation makes a saved input reusable across searches. See [[task:#69]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/69) and [PR #71](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/71).

![Public records pass through Python import and normalization into SQLite. Flask queries SQLite and returns matches to the Leaflet map.](../docs/design/diagrams/data-flow.png)

*[Figure 4 — Proposed data flow from source snapshot to map](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/develop/docs/design/data-flow.md).*

### Map and filters wireframe

Figure 5 shows how a user selects a center, applies radius and incident filters, and opens a matching marker in the detail panel. The [editable design and interaction notes](../docs/design/map-filters-wireframe.md) are tracked in [[task:#80]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/80).

![Proposed map page with filter controls, a search boundary, matching markers, an incident detail panel, and the no-results message](../docs/design/diagrams/map-filters-wireframe.png)

*Figure 5 — Proposed map and filters wireframe. The no-results state keeps the applied boundary and clears old markers.*

Figure 6 proposes that Flask validate the center, radius, and active filters before querying SQLite. On success, the browser replaces the previous markers and redraws the applied boundary. Zero matches clear the markers and show a message. Errors preserve the last successful result with a visible error message, and an older response cannot replace a newer one. The sequence illustrates a possible request in kilometers. The current filter works in miles and includes boundary points, so the request and map-drawing units must be made consistent during integration. See [[task:#70]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/70) and [PR #71](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/71).

![The browser sends a radius search to Flask, which validates the request and queries SQLite. The sequence shows matches, zero results, errors, and stale responses.](../docs/design/diagrams/radius-search-sequence.png)

*[Figure 6 — Proposed radius-search request and response sequence](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/develop/docs/design/radius-search-sequence.md).*

### Goal 1 requirements and planned activities

Goal 1 establishes the data foundation used by the map and analysis components. Its purpose is to preserve the meaning of public records while converting differences in source structure into a consistent representation. A record must remain identifiable after normalization, storage, and retrieval. Missing or uncertain information must also remain visible so that later application features do not treat incomplete records as complete observations. This goal is tracked in [[epic:#3]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/3), with collection, standardization, and storage requirements defined in the [Goal 1 specification](../docs/specs/crime-data-foundation.md).

#### Source evaluation and collection

Source evaluation begins with identifying the publisher, access method, available fields, coverage period, and known limitations. A source must provide enough information to support the intended application behavior, but public visibility alone does not establish that its records are suitable for every use. The team must also examine the meaning of the records, location precision, missing values, and any conditions affecting collection or redistribution. These decisions support the collection objective in [[story:#4]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/4).

The current prototype uses an inspected response from Costa Mesa’s burglary-related layer 57. The saved sample contains 19 historical calls for service. These records represent reported calls rather than confirmed crime counts. A canceled call and a call requiring a report may have different meanings even when they appear within the same source layer. The application must preserve the available description and disposition rather than interpret every row as a confirmed burglary.

The [source evaluation document](../docs/crime-data-sources.md) records the inspected fields and limitations. The historical dates in the sample demonstrate why the application must examine record dates rather than assume that a source label describes the actual coverage period. The sample supports development and verification of the import workflow; its size does not establish a final minimum dataset requirement.

The prototype follows a saved-snapshot approach. A source response can be inspected and processed repeatedly without requesting new provider data during every map interaction. This makes it possible to compare normalization and database results against the same input. It also separates preparation failures from application searches: an unavailable provider does not have to interrupt exploration of records already loaded locally.

Source identification is tracked in [[task:#8]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/8), and verification of the required source fields is tracked in [[task:#9]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/9). Final source adoption, reuse terms, and refresh frequency remain unresolved. Additional cities, including Anaheim and Fullerton, are possible future sources. Their integration would require separate evaluation and field mappings; the existing Costa Mesa normalizer does not establish support for those sources.

#### Standardized record structure

The standardization objective defines a shared representation between source collection and database storage. Without this representation, each downstream component would need to interpret provider-specific field names and missing-value conventions. The exchange format instead gives the importer, database loader, and later application features a common set of fields. This work supports [[story:#5]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/5).

The [standardized data format](../docs/crime-data-format.md) defines a UTF-8 JSON array containing 17 fields per accepted record. These fields cover source identity, record classification, incident descriptions, location information, date and time, coordinates, disposition, and quality flags. Some fields may contain null values because the source does not provide verified information. Requiring the field to exist makes the structure predictable without requiring the normalizer to invent a value.

The combination of `source` and `source_record_id` identifies a record. A source record identifier is stored as text because its meaning is an identifier rather than a quantity. For example, an identifier containing leading zeros must retain those zeros. Source identity is also necessary for future expansion because two agencies may use the same record number for unrelated events.

The format separates a standardized crime category from the original source code and description. The category supports consistent filtering, while the original values preserve the provider’s wording for inspection. The current normalizer assigns the burglary category based on the selected Costa Mesa layer. This behavior must not be generalized to unrelated source layers or other cities without a verified mapping.

The format also distinguishes the event’s classification from its geographic precision. A call for service remains a call for service after normalization, and a block-level location remains block-level. Displaying a marker does not establish that its coordinates identify an exact address.

*Table 1 — Selected field conversions for a synthetic Costa Mesa-shaped test record.*

| Source field or context | Input | Standardized field | Output |
|---|---|---|---|
| Costa Mesa layer 57 mapping | Burglary-related layer | `source` | `costa_mesa_police_incidents` |
| `ID` | `000123` | `source_record_id` | `"000123"` |
| Source classification | Call for service | `record_kind` | `call_for_service` |
| Evaluated layer | Burglary | `crime_type` | `burglary` |
| `CallDate` | `07/26/2025` | `incident_date` | `2025-07-26` |
| `CallTime` | `12:12:51` | `incident_time` | `12:12:51` |
| `Dispo` | Spaces only | `disposition` | `null` |
| Unverified source timezone | Unknown | `timezone` | `null` |
| Source location precision | Block-level | `location_precision` | `block` |
| Validation results | Timezone unverified; location not exact | `quality_flags` | `timezone_unverified`, `location_not_exact` |

This an example and shows selected fields rather than all 17 exchange fields. The conversion rules are defined in [Standardized Crime Data Format](../docs/crime-data-format.md). [[task:#10]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/10) [[task:#11]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/11)

#### Normalization and incomplete records

The implemented normalizer converts Costa Mesa layer 57 features into the standardized representation. It trims surrounding whitespace and represents missing optional information as null. This allows the loader and application to distinguish an unavailable value from an actual value supplied by the source.

Dates and times require validation before they can support reliable filtering. The normalizer converts valid source dates into the standardized year-month-day representation and validates time values. Missing or invalid date and time values are represented as null and accompanied by the appropriate quality flags. The source timezone remains null because it has not been verified. The presence of a date and time does not justify assigning a timezone without evidence.

Coordinate validation checks whether latitude and longitude are finite numeric values within their permitted ranges. Missing coordinates are not replaced with zero, because zero is a real coordinate value and would create a misleading location. If either coordinate is missing or invalid, both standardized coordinates become null and the record receives a quality flag. The current incidents API excludes records without valid coordinate pairs from its map response.

The Costa Mesa mapping uses longitude and latitude returned in the requested geographic coordinate system, EPSG:4326. The normalizer does not provide a general coordinate-conversion service for arbitrary sources. A new source using a different coordinate system would therefore require an explicit conversion decision before its locations could be used by the map.

Quality flags preserve uncertainty alongside the standardized values. They allow later components to distinguish a record that lacks coordinates from one that has usable coordinates but an approximate location. Keeping this information with the record supports appropriate downstream behavior without silently discarding every incomplete observation.

Records missing a required source record identifier are held rather than accepted. The current normalizer assigns the source identifier from its Costa Mesa mapping. Identical repeated records are removed from accepted output. When a later record has the same identity but conflicting values, the first accepted version is retained and the conflicting version is held for review. Format definition and normalization are tracked in [[task:#10]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/10) and [[task:#11]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/11).

#### Database structure and loading

The prototype stores standardized records in SQLite. A local database fits the current application because it can be created and queried without configuring a separate database server. It also provides relational constraints and repeatable queries for a saved dataset. This selection supports the present localhost prototype; it does not establish that the same deployment design will satisfy every future hosting or concurrency requirement.

The schema separates incident values from associated quality flags. Each incident receives an internal integer key, while the source and source record identifier remain its external identity. A uniqueness constraint on that pair prevents repeated imports from creating multiple database rows for the same source record.

Quality flags are stored as related rows because an incident can have several flags. Each flag references its incident through a foreign key, and the combination of incident key and flag name prevents duplicate flags for the same incident. Retrieval reconstructs the standardized record together with its quality information. This relationship is documented in the [database entity relationship design](../docs/design/crime-database-er.md).

The loader checks whether a record with the same source identity already exists. An identical stored record is counted as unchanged. A conflicting record is held rather than silently overwriting the stored values. Newly accepted records are inserted with their quality flags. The loading summary reports inserted, unchanged, and held records so that the outcome of an import can be inspected.

Parameterized SQL statements pass record values separately from SQL command text. This supports descriptions and location strings containing punctuation and avoids constructing SQL commands by concatenating source values. Database constraints provide an additional check when a record is inserted.

Schema and loading work support [[story:#28]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/28) and are tracked in [[task:#32]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/32) and [[task:#35]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/35).

#### Retrieval and application boundaries

Retrieval must preserve the standardized values stored during import. The implemented retrieval function looks up a record by its source identity and returns its incident fields and quality flags. Quality flags are returned in a consistent sorted order. This provides a way to compare a stored record with the accepted input and supports the retrieval work in [[task:#36]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/36).

The Flask map API serves a narrower purpose than complete record retrieval. Its current response selects the fields needed by the map and excludes records with unusable coordinates. Consequently, the map response should not be treated as a complete export of all 17 standardized fields and associated quality flags.

Later filtering and analysis integration must define which stored fields each operation requires. A record without coordinates cannot participate in a radius calculation, while a record without a date cannot participate in a date-based selection. These limitations should be applied according to the operation rather than resolved by inventing missing information.

#### Verification and acceptance

Goal 1 verification compares known source fixtures, normalized values, and retrieved database records. Normalizer tests examine field mappings, identifiers, missing values, date and time handling, coordinate validation, and duplicate cases. Loader tests examine insertion, repeated loading, conflicting identities, and retrieval of values and flags.

On a fresh database, the expected stored count is the number of unique accepted records in the test input. Count checks must be accompanied by value comparisons because the correct number of rows alone does not prove that their contents are correct. Retrieval checks therefore compare the stored fields and flags with the expected standardized records.

The current verification function detects missing expected records and differences between stored values and supplied input. Its count check detects a count below the number of expected unique identities; it does not independently reject every unexpected extra row in an existing database. The fresh-database count test provides the separate exact-count check.

Repeated loading provides another acceptance condition. Loading identical accepted input again must leave stored values and record counts unchanged. Previous prototype verification demonstrated an initial load of 19 Costa Mesa sample records followed by a repeated load reporting those records as unchanged. This demonstrates repeatability for that sample rather than a performance or completeness claim about larger datasets.

The completed Flask route tests provide additional evidence at the application boundary. They check that the map page is served, that the incidents response contains the expected records in order, that records without coordinates are excluded, that an empty database produces an empty result, and that an unavailable database produces HTTP 503. These tests verify server responses. Browser interactions and JavaScript marker updates require separate verification. This coverage is tracked in [[task:#93]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/93).

#### Non-functional requirements and open questions

The data foundation must support reproducible imports, preserve source identity, and expose uncertainty. A saved input and a documented mapping should make an import explainable to another team member. Repeated imports must avoid accidental duplication, and conflicting records must remain visible for investigation rather than being silently overwritten.

Maintainability depends on separating provider-specific mappings from the shared exchange format and database behavior. Adding another city should involve evaluating and adapting that source while preserving the meaning of existing records. A source-specific implementation must not imply that every public crime dataset follows the same categories, identifiers, or time conventions.

Several decisions remain open: the final source set, minimum dataset size, reuse conditions, timezone verification, update frequency, handling of source corrections, and the interface connecting stored records to analysis. Multi-city comparisons would also require examining differences in reporting coverage and event classification before combining counts.

The written Goal 1 specification is tracked in [[task:#79]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/79). This expanded explanation of the implemented data foundation, its requirements, and its remaining decisions is tracked in [[task:#95]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/95).

### Goal 2 requirements and planned activities

A user who selects an area on the map should be able to answer two questions about the records inside it. How many records match the selection, and how do those records break down by reported type, date and hour? The unit of analysis is one source record. A single marker can open a popup containing several calls from the same block. Counting markers would make a block with five calls look the same as a block with one. The [Goal 2 specification](../docs/specs/crime-pattern-analysis.md) therefore requires the map, totals and charts to use the same selected records. The Preview documented the analysis and its verification under [[task:#101]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/101). The final expansion is tracked in [[task:#118]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/118).

#### Following a selection from the map to the summary

Objectives 2.1 and 2.2 use the same selection at different stages. Objective 2.1 determines which records belong in the selected area and computes their frequencies. Objective 2.2 presents the results so a reader can compare categories and inspect the records behind a count. For example, a reader can center the map near a library, choose a one-mile radius, and restrict the search to the reported burglary category. A useful result lets that reader open a marker and see the records contributing to the displayed total. The selection is defined by the stored coordinates, active filters and saved dataset. Its interpretation depends on the source classification and coverage described in §1.

In the Flask prototype, panning places the intended center under the middle of the map. Submitting the area form records that center and the radius in miles. The circle displays the applied selection, so subsequent panning leaves that selection tied to the original center until the form is submitted again. Changing city or reported type reuses the applied center and radius. This distinction lets the user inspect another part of the map without accidentally changing the records counted in the current summary.

The page sends the center and radius to the [map endpoint](../prototype/app.py), with city and reported type when those filters are active. Flask reads the saved SQLite records and prepares eligible mapped rows. It selects the records inside the radius, then applies the city and type filters. The frequency module receives the resulting collection. The response supplies the selected records, total and counts by reported type. The page builds marker popups and the summary from this response. With an active selection, it preserves the displayed circle and uses the same records for both presentations.

This arrangement gives a reviewer a direct way to investigate a disagreement. First confirm the center, radius and filter values. Then compare the source identifiers in the response with the identifiers in the popups. Finally compare the resulting record count and category groups with the summary. A discrepancy in the response can be traced to selection or grouping. A response that agrees with the fixture, paired with a mismatch on screen, points the review toward rendering. This procedure also works when several rows share a coordinate.

The ordinary browsing view serves a different purpose. Without an active area, the map shows its filtered set of mapped records and the source coverage text describes the city snapshots. After an area is applied, the selected-area message and chart describe the current query. An empty area can coexist with a city-wide coverage count greater than zero. The city-wide figure describes data availability, while the empty area describes the current selection. The standalone HTML snapshot supports browsing its embedded records. Reproducing the area query and chart requires the Flask application, as described in the [prototype instructions](../prototype/README.md).

#### Applying the radius and deciding which records count

The [area filter](../prototype/area_filter.py) treats the search as a circle around the submitted center. It uses great-circle distance so the comparison is expressed in miles even though the inputs are latitude and longitude. Its inclusion rule is distance less than or equal to the chosen radius. A record on the boundary therefore belongs to the selection. A zero-mile radius is valid and makes a useful test because it admits records at the exact stored center, even when several records share that point. Invalid center or radius values fail input validation. A successful query with no matches gives the reader a meaningful zero for the particular request.

Source locations limit what a radius result can establish. An interpolated point on a block gives the prototype a consistent position to test against the circle. If the point lies near the boundary, another part of the same block could lie on the other side. The search makes a reproducible decision using the stored position and the popup retains the precision label. A record lacking a usable position stays in the stored sample but cannot contribute to any radius result. The [multi-city map notes](../docs/multi-city-map.md) describe how approximate locations are derived and retained for review.

The saved data give three different denominators. There are 370 stored records, 353 records with plotted positions and 310 mapped locations when grouped by city and coordinates. The first number describes the import, the second describes the records available for spatial analysis, and the third describes visual grouping for the full map. For Fullerton, 88 of 96 stored calls are plotted. Even a circle wide enough to include all 88 plotted calls supplies no location evidence for the eight remaining calls. For a filtered area, the selected total can be smaller still. It must be derived from the response to that query.

This also explains why a map and chart can show different-looking quantities while agreeing. Consider a popup with two reported calls at one mapped point. That point contributes one marker and two records. If the calls have different categories, each category gets one record. If the calls share the same category, the category count is two. Counting markers would undercount the observed records and could alter the relative height of the bars in a different visualization. Comparing source ID and source together preserves identity when separate datasets use similar identifiers.

#### Interpreting counts by reported category, date and hour

The [frequency module](../prototype/crime_frequency.py) counts each selected source record once in the overall total. It groups available types and independently reads the standardized date and time fields. This matters when data is incomplete. A usable date contributes to a daily count even when the source provides no time. A usable time can contribute to an hour bucket when the date is missing. An hour bucket such as 09:00 covers clock times from 09:00 through the end of that hour and combines those records across dates. The module reads the supplied clock time without converting it to a shared timezone.

In the full saved map snapshot, dates are available for 353 of 353 mapped records. Usable times are available for 107 of those records, about 30%. Thus a daily breakdown can describe every mapped record in that snapshot, while the hourly breakdown describes the 107 records with known times. For a particular radius query those denominators must be recomputed for the selected rows. The prototype has no basis for assigning missing hours to midnight or distributing them across the day. Leaving those records in the total and out of the hour groups preserves what the sources supplied.

Category comparisons require similar care. A burglary-related call for service can describe an alarm or request for dispatch, while an incident record comes from a different reporting process. The prototype preserves the source and record kind for inspection. A chart compares the selected rows using their available categories. It cannot establish a confirmed crime count or compare safety across cities, because coverage periods, event definitions and location availability differ. A small value can reflect which records the snapshot contains as well as the area and filters the reader chose.

The current browser summary displays total and counts grouped by reported type. The analysis module already calculates date and hour groups for other callers, and the browser response for the area summary currently returns category counts. Displaying date and hour groups in the browser is an integration activity. A future review can compare those groups with independent counts over the same selected IDs and check that the view displays how many records contributed to each time breakdown. The team still needs to settle how to handle timezones across sources and whether a particular analysis should exclude canceled calls.

#### Reading the category chart

The chart puts a horizontal bar beside each exact category count. A full bar represents all records in the active selection. The bar displays the category count divided by that selection's total. For example, one theft record in a three-record selection displays one third of the scale. A city or type filter can change the denominator. If the filter leaves only that theft record, it displays a full bar and the exact count beside it remains one. Readers comparing separate searches should compare both the count and the selection total, since two bars of equal length can represent very different numbers of records.

The application derives the Unclassified count by subtracting the sum of classified counts from the selected total. It shows that row when the result is positive. This makes it possible to reconcile the rows to the total even when some records lack a category. Keeping the numerical column alongside the bars allows a reader to check the result without judging length by eye. The proportional bar answers how the selected records are distributed, and the number answers how many records contributed to that category. Both values are available in the same view.

The chart follows the active selection. Changing the radius and applying it again sends a new query. Changing a city or category filter redraws the chart for the current area. When an earlier request is still running, the page cancels it as a new selection starts. This prevents an earlier query from restoring a chart that belongs to different filters. An empty result clears the rows and displays the no-match message. Clearing the area hides the chart and returns the map to its current browsing filters. If the request fails, the application shows that the area results are unavailable and keeps the previous chart hidden. These states help the reader distinguish a valid zero from unavailable results.

#### Verifying Objectives 2.1 and 2.2

Goal 2 verification uses two kinds of evidence. A controlled fixture supplies a known answer that can be checked row by row. A saved-data run shows whether the same operation works with the prototype's real data shapes and incomplete fields. The following table records what each layer can verify. It links the test scope to the relevant objective so a reviewer can locate evidence when an outcome fails.

| Objective and layer | Check | Expected evidence |
|---|---|---|
| 2.1, distance calculation | Use records inside, on and outside a known boundary | Inside and boundary records are included. Outside records and rows without usable coordinates are excluded. |
| 2.1, frequency computation | Pass standardized SQLite records through area selection and frequency analysis | The expected source IDs, total, categories, dates and hours agree with fixture values. Missing components affect only their own groups. |
| 2.2, Flask response | Compare selected identities with the returned total and category groups | The total equals the selected row count. City and type filters apply within the chosen radius. |
| 2.2, browser summary | Apply an area, widen it, change the type filter and clear it | Counts and bar values update using the current selection. Empty and cleared selections leave no visible stale chart. |

The [Flask fixture](../prototype/test_app.py) illustrates the whole comparison. At a radius of zero, it has a burglary record and one unclassified record at the center. The expected total is two. The chart shows two rows, each with count one and a bar maximum of two. At two miles a theft record also qualifies, bringing the total to three and giving each row a bar maximum of three. Applying a theft filter leaves a single theft record and a maximum of one. An empty selection hides the chart and removes its bars. The test also checks the transition from a filter change back to a valid selection and then to a cleared area. These expectations are explicit assertions in the chart regression.

The browser regression exercises the actual page events in headless Chrome or Chromium. It uses responses from the SQLite fixture and an offline substitute for Leaflet's drawing layer. That setup verifies how the form and filters update chart counts while keeping tile availability out of the test. During a live review, the team can open the Flask map, apply a known selection, inspect the visible circle and compare popup source IDs with the displayed total and chart. The [statistics and visualization guide](../docs/crime-statistics-visualization.md) provides the setup and focused test command, and [PR #109](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/109) records the chart implementation and its verification.

#### Comparing ways to select and summarize an area

The prototype uses a circle because the input can be described with a center and one distance. This makes a saved query easy to reproduce and gives the reviewer a known boundary to test. A neighborhood polygon would answer a different question about membership in an administrative or user-drawn area. It would require a polygon source or drawing control, a rule for boundary points, and tests against the selected geometry. A map viewport would provide an immediate view of visible records but would change its geographic extent with zoom and screen size. Those approaches can be evaluated if a future user story calls for them. The current proposal uses the circular selection already supported by the prototype and linked to Objective 2.1.

An area query can also be carried out in several places. The ordinary browsing view already has the mapped records for the city and category controls. Computing the radius there could give quick feedback on that copy of the data, but the client would then need to reproduce the server's membership and frequency rules. The current Flask path uses the existing Python modules and supplies the result for both popups and the summary. A database-side spatial query would become worth investigating if a later dataset is too large to read and filter this way. A comparison would need to use the same input rows and document any differences in units, boundary behavior and treatment of null coordinates. A faster implementation would still need to return the same expected IDs in the existing fixture.

The chart also involves a choice about what to encode. Exact counts support direct verification against the underlying rows. Shares of the current selection answer whether one category makes up a large or small portion of that group. A chart based only on the largest category would always show one full-length bar even if several other categories together made up most of the results. A scale based on the selected total gives the displayed fractions a common interpretation within the selection. Across searches, the reader needs the displayed total to interpret a change in bar length. The accompanying count supports those comparisons.

| Approach | Question it answers | Evidence needed to verify it |
|---|---|---|
| Radius around the applied center, implemented | Which mapped records are within this distance of this position? | Stored coordinates, chosen units and a test at the exact boundary. |
| Viewport-based selection, possible extension | Which mapped records are visible at this zoom and screen size? | Captured map bounds and tests covering viewport changes. |
| Polygon selection, possible extension | Which positions fall inside a specified neighborhood or user-drawn area? | Polygon geometry, coordinate system, an explicit boundary rule and known test points. |

#### Demonstrating a reproducible search

A demo reviewer can build the database from the saved snapshots and launch Flask using the repository instructions. In the browsing view, confirm that the three sources are available and that the coverage figures describe mapped and unmapped records. Choose a location close to a visible marker and make a note of the source ID available in its popup. Apply a one-mile selection around the map center, keep the same filters, and record the selected total shown under the area controls. Open the retained marker if it still qualifies and identify the records in its popup. A single dot may account for more than one row in the total.

Next change one control at a time. With a smaller radius and an unchanged center, the set of returned record identities must be a subset of the larger-radius set. With a new type filter and unchanged circle, each remaining record must match the requested category, and the total must reflect that narrower set. If the area is cleared, the marker layer should return to the browsing selection for the current city and type. These comparisons provide a useful manual check even when the reviewer chooses a different starting position. The exact numbers for the controlled fixture are listed above because the stored test positions give an independent expected answer.

| Demo action | What to record | What to compare |
|---|---|---|
| Apply an area | Center, radius, active filters and selected total | Popup record IDs and the sum of category rows, including Unclassified. |
| Reduce the radius at the same center | The two radii and both totals | Whether the smaller selection contains only records from the larger one. |
| Change the reported type | The applied type and the chart count | Whether each retained popup record matches the type and the bar scale uses the new total. |
| Apply an empty area | Empty-result message and chart visibility | Whether previous markers and chart values disappear. |
| Clear the area | Current city/type and restored markers | Whether the page resumes browsing with the selected filters. |

Record membership can also be checked without counting popups. For a known center, independently compute which fixture coordinates fall within the radius and list the source identifiers that should be present. Fetch the area result through Flask and compare the identifiers first. Then group the expected rows by reported type and check the count and proportion of each group. A matching total alone could conceal an error if one expected record were dropped and one out-of-area record were included in its place. The same identity-first comparison helps verify results when different categories share a coordinate or similarly named records come from different sources.

An older synthetic example in the [frequency tests](../prototype/test_crime_frequency.py) provides a separate check on temporal grouping. In a two-mile selection centered at 33.84, −117.91, the expected total is three across two coordinate pairs. The type groups contain two thefts and one assault. The dates contribute two records on October 19 and one on October 20. Combining matching clock hours across both dates gives two records at 09:00 and one at 21:00. This example checks the calculation independently of chart rendering and gives a reviewer counts small enough to reproduce manually.

#### Checking coverage when presenting results

The distinction between the import and the mapped sample is visible in the table below. The figures come from the saved snapshot documented in the [multi-city map notes](../docs/multi-city-map.md). Subtracting the mapped count from the stored count gives the records that cannot participate in radius comparisons. The table makes that difference visible by source so a reader can explain why the full map and the database show different totals.

| Source city | Stored records | Plotted records | Records without plotted positions |
|---|---:|---:|---:|
| Costa Mesa | 19 | 19 | 0 |
| Fullerton | 96 | 88 | 8 |
| Anaheim | 255 | 246 | 9 |
| Combined snapshot | 370 | 353 | 17 |

A map screenshot or chart used in a review should identify the applied city, type and radius and distinguish the overall snapshot from the selection shown. For example, a reviewer looking at a Fullerton chart should be able to tell whether it depicts all plotted Fullerton calls or only the calls within a particular circle. If the selection includes approximate points, the marker details supply context for any selected calls near the circle edge. A reviewer can reproduce the query with the same center and stored dataset and check the counts without needing to know the precise addresses behind the approximate points.

A follow-up test for timestamp display can use a fixture with one record that has both a date and an hour and another with the same date but an unknown hour. The expected daily total for that date is two. The expected hourly contribution is one, with one selected record lacking a usable hour. Auditing those three figures against the same selected IDs would show that the date and hour panels explain their coverage and still reconcile to the category summary's overall count.

#### Recording limitations and follow-up evidence

For the final review, the affected parts of the pipeline can be evaluated separately when a case disagrees. For example, a date group might match the stored dates even when the number of usable hours is lower than expected. The reviewer should inspect the rows with missing hours and confirm that the source actually lacks those timestamps. If a chart value changes without a corresponding set of marker records, capture the request parameters and selected IDs before changing any controls. Those inputs make the case reproducible and help establish whether the discrepancy first appears in the data, query or display.

A further check for the next iteration is to pair filter combinations with deliberate missing values. In a fixture with a dated record lacking a time, a date filter can include that record if the date qualifies. A filter requiring an hour needs a documented rule for records with no usable hour. The same rule must govern the map and chart and be visible in the test's expected IDs. Validating one city with known hours and another with mostly unknown hours helps illustrate why a single chart coverage percentage does not describe every search. Comparing those results with the saved-data coverage report keeps the documentation tied to the actual inputs.

The current implementation has been checked with bounded class snapshots and purpose-built fixtures. To set a response-time requirement in CPSC 491, the team can agree on a representative stored dataset, a standard query, and the machine and browser configuration used for measurement. Timing should distinguish the first load from an area update and should include a query that yields many markers. The current tests establish correctness for their fixtures. The proposed timing exercise would supply evidence for a performance requirement once the team agrees on a target.

For the next integration review, the team can use the same procedure after adding combined date or time controls. Test one selection with complete timestamps and another with a mix of known and missing times. For each, record the applied filters, expected IDs, overall count and eligible timestamp count. Compare map popups and summaries against those IDs and repeat after clearing the filters. A documented fixture and a saved-data walkthrough give later reviewers separate evidence of correctness and usability. A response-time target remains an open decision and should be set against a named dataset and environment before reporting performance as an acceptance result.

### Goal 3 requirements and planned activities

Goal 3 covers a desktop browser map with pan and zoom, selectable markers, and combined location, category, date, and time filters. Users must be able to choose a center and radius, see the applied circle, and inspect the available details for a marker. Controls must identify the distance unit clearly. Markers and radius results require usable coordinates. The map must show source-provided details and indicate when values are unavailable. Live tracking, report submission, and emergency alerts are outside the planned scope.

Acceptance under the [Goal 3 specification](../docs/specs/crime-map.md) and [[task:#68]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/68) requires a known dataset that demonstrates pan and zoom, correct marker details, individual filters and their intersection, inclusion of boundary records, exclusion of invalid locations, and the no-results state shown in Figure 5. Repeat searches must update the boundary and marker set together. A search failure must leave the last successful result visible and explain the failure.

The initial Flask and Leaflet demo serves the map and retrieves SQLite records. The map setup and data connection are tracked in [[task:#23]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/23), [[task:#24]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/24). The demo groups records at shared coordinates into selectable markers. The broader marker work is tracked in [[task:#27]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/27). Filter controls and result updates are tracked in [[task:#29]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/29), [[task:#30]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/30), [[task:#31]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/31), and center selection and boundary display under [[task:#33]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/33), [[task:#34]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/34). Basemap terms for broader use, offline behavior, the search API contract, displayed radius units and bounds, and the desktop performance target still need agreement.

### Implemented modules and verification

For Goal 1, [the normalizer](../prototype/normalize.py) converts the bundled Costa Mesa layer 57 snapshot into standardized JSON. Its tests check missing and invalid values, leading-zero identifiers, and duplicate handling against the exchange format. [The schema](../prototype/schema.sql) and [loader](../prototype/load_db.py) store records and their quality flags in SQLite. Loader tests check stored counts and retrieved values, verify that a repeat load leaves the database unchanged, and detect conflicting records or changes to stored data.

For Goal 2, [the area filter](../prototype/area_filter.py) selects records by Haversine distance in miles. Its tests cover inside, outside, and boundary points, zero radius, and invalid coordinates. [The frequency module](../prototype/crime_frequency.py) returns a total and groups by type, date, and hour of day. Its tests compare counts with expected values and confirm that missing grouping values do not remove records from the total. On the Flask page, applying a radius sends the map center, radius in miles and active city and type filters to `/api/map-incidents`. The response supplies both the records displayed by the map and the category counts displayed below it. A SQLite route test places two calls at the same point, one without a category. A zero-mile search includes both calls, while a two-mile search also includes a third record. This checks that the summary counts records at a shared location and keeps unclassified calls in its total. See [[task:#19]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/19) and the [selection checks](../docs/crime-statistics-visualization.md).

For Goal 3, [the Flask app](../prototype/app.py) serves the Leaflet page at `/` and reads SQLite in read-only mode through `/api/incidents`. The endpoint returns records with valid coordinates. The page groups them into markers and shows the associated calls when a marker is selected. [PR #84](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/84) records a fresh-clone check in which the loader verified 19 records, the map showed 13 mapped locations, both routes returned HTTP 200, and all 51 existing tests passed. These checks cover loading and display for the bundled sample. Flask route tests now cover the map page, expected incident responses, exclusion of records without coordinates, empty database results, and an unavailable database response under [[task:#93]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/93). The route tests also exercise the radius together with city and type filters. Browser verification of all Goal 3 acceptance criteria, including date and time controls, remains outstanding.

### Design decisions and unresolved interfaces

The [ER design](../docs/design/crime-database-er.md), [data flow](../docs/design/data-flow.md), and [radius-search sequence](../docs/design/radius-search-sequence.md) describe the model and planned exchanges. The [architecture](../docs/design/architecture.md) and [system context](../docs/design/system-context.md) are tracked under [[task:#66]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/66). 
The design alternatives and trade-offs discussed below are documented under [[task:#89]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/89). 

Database selection: SQLite was selected for the initial prototype because it supports local storage and querying without requiring a separate database server. A server based database, like PostgreSQL, is an alternative that could better support larger deployments and multiple users. However, it would need additional configuration, hosting, and maintenance requirements. Since the initial Crime Busters application operates on localhost, SQLite provides a simpler approach for development, testing, and demonstrating database functionality. A server based database may be used past the prototype.

Backend framework: Flask was selected as the backend framework because it provides a lightweight way to serve the web application and connect the interface to SQLite. Alternatives include Django and FastAPI. Django provides additional built-in functionality for larger web applications, but its broader structure would introduce components that are not currently required. FastAPI provides request validation and API development capabilities, but adopting it would require a different application structure. Flask was chosen because the prototype primarily needs to serve the map page, retrieve incident records, and eventually process search requests.

Interactive mapping library: Leaflet was selected to display crime incidents on an interactive map. Alternatives include Google Maps and Mapbox, which provide mapping services and additional visualization capabilities. However, these alternatives can introduce API key management, service-specific integration, and usage or billing considerations. Leaflet is an open-source mapping library that supports markers, popups, zooming, and panning without requiring a proprietary mapping framework. It therefore provides the functionality needed for the current prototype. The application still depends on external map tiles, and the terms of the selected basemap provider must be reviewed before broader deployment.

Frontend architecture: The initial interface uses HTML, CSS, and JavaScript with Flask templates rather than a separate frontend framework such as React. A component-based framework could help organize a larger interface with more complex state management and reusable components. However, it would introduce additional dependencies, build tools, and integration work. The current approach allows Leaflet to be integrated directly into the application while keeping the initial implementation relatively simple. A frontend framework may be reconsidered if the interface grows significantly in complexity.

Search parameters, error presentation and chart layout still require design. The next integrated acceptance check will compare matching map records and summaries from the same search. The §4 draft was tracked in [[task:#60]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/60), and the §3 approach in [[task:#65]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/65).

The team repository and earlier proposal sections are documented in [[task:#42]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/42), [[task:#49]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/49), [[task:#51]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/51), [[task:#53]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/53), [[task:#58]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/58). The separate Sprint 1 retrospective is tracked in [[task:#62]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/62).

Flask route tests use a temporary SQLite database created from the project schema. They verify that the map route serves the expected HTML page and that the incidents API returns the expected records, excludes records without coordinates, returns an empty list for an empty database, and reports an unavailable database with HTTP 503. These tests verify server responses; browser JavaScript interactions require separate testing. [[task:#93]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/93)

## 5. Project Outcomes

The repository includes the public source samples, normalization and database-building scripts, the Flask application, and the tests used to check it. The saved samples contain 370 records from Costa Mesa, Fullerton and Anaheim. Of those, 353 can be mapped at 310 distinct city/coordinate locations. The other 17 remain in SQLite with their source information. The [coverage notes](../docs/multi-city-map.md) identify where the project obtained or estimated coordinates and which records remain unresolved.

To reproduce the demonstration on macOS or Linux, start in a fresh clone with Python 3 installed. The build creates a local SQLite database from the saved inputs. Run the build once for that clone.

```sh
cd prototype
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build_map_db.py
python -m flask --app app run --port 5051
```

Open `http://127.0.0.1:5051`, pan to a mapped location, enter a radius in miles, and choose **Analyze around map center**. Change the city or reported type and compare the category counts with the total and the records in the marker popups. Two records on one block can contribute two observations to the table and one point to the map. **Clear area** restores the city and type selection across the map. Leaflet and the basemap need internet access for this demonstration. The [prototype guide](../prototype/README.md) also explains how to serve the standalone marker snapshot.

## 6. Project Timeline

The proposed CPSC 491 sequence begins with approval of the input snapshots and a reproducible import into SQLite. A working browser map provides the integration point for selection, filtering and summaries. A fresh-clone run and a review of the acceptance tests finish the sequence.

### Goal 1: Crime Data Collection and Database

Goal 1 focuses on collecting, standardizing, and storing public crime data for use by the interactive map and crime pattern analysis features. During CPSC 491, the team plans to verify existing data sources, improve normalization and validation, and ensure that the SQLite database correctly stores and retrieves standardized crime records.

| Spring 2027 target | Objective and task | Estimated hours | Evidence at the milestone |
|---|---|---:|---|
| Jan 25–Feb 5       | 1.1 — Review and verify public crime datasets |               6 | Confirm source availability, supported fields, coverage periods, and data limitations.                                 |
| Feb 8–19           | 1.2 — Validate and normalize crime records    |              10 | Test field standardization, missing-value handling, duplicate detection, and consistency across multiple datasets.     |
| Feb 22–Mar 5       | 1.3 — Verify SQLite storage and retrieval   |              10 | Confirm correct database imports, record counts, query results, and handling of invalid records using automated tests. |

The estimated effort for Goal 1 is **26 hours**, consisting of 6 hours for Objective 1.1, 10 hours for Objective 1.2, and 10 hours for Objective 1.3.

### Goal 2: Crime Pattern Analysis
 The Goal 2 schedule below estimates Mike's work to validate and extend the CPSC 490 prototype during spring 2027. These dates are planning targets and the hours are estimates for one contributor.

| Spring 2027 target | Objective and task | Estimated hours | Evidence at the milestone |
|---|---|---:|---|
| Jan 25–Feb 5 | 2.1 · Selected-area membership, [[task:#17]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/17) | 6 | Record the expected IDs for a frozen sample with inside, boundary, outside and shared-location cases. Compare the returned IDs with that list. |
| Feb 8–19 | 2.1 · Frequency calculation, [[task:#18]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/18) | 8 | Reconcile totals by type, date and hour with independent SQL queries. Account separately for missing fields. |
| Feb 22–Mar 5 | 2.2 · Summary integration, [[task:#19]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/19) | 8 | For two saved selections, match the map record IDs, total and category counts. Include an empty selection. |
| Mar 8–19 | 2.2 · Chart and interaction checks, [[task:#20]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/20) | 10 | Change the area and filters in the browser. Verify each displayed count, the chart scale and the empty state, then repeat the demonstration from a fresh checkout. |

The estimate totals 32 hours, with 14 for Objective 2.1 and 18 for Objective 2.2. It assumes the team can retain a fixed set of test records and reuse the current SQLite and Flask interfaces. If a source snapshot changes, preserve the original fixture to distinguish an input change from a calculation error. If the map interface changes before integration, verify the expected records and counts at the API first, then repeat the browser checks after the new controls are available. These planning assumptions and acceptance checks are tracked under [[task:#107]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/107).

### Goal 3: Interactive Crime Map

Goal 3 focuses on completing and testing the interactive crime map so users can accurately search, filter, and inspect crime incidents. During CPSC 491, the team plans to improve marker interactions, implement and verify combined filters, and ensure that radius-based searches return accurate incident records.

| Spring 2027 target | Objective and task | Estimated hours | Evidence at the milestone |
|---|---|---:|---|
| Jan 25–Feb 12      | 3.1 — Interactive map markers and incident details |              10 | Verify that markers display the correct incident information, selecting a marker opens its details, and multiple incidents at the same location are handled correctly. |
| Feb 15–Mar 5       | 3.2 — Search and combined filters                  |              16 | Test city, crime type, date, and time filters individually and in combination. Verify that the displayed markers match the expected database results.                  |
| Mar 8–19           | 3.3 — Custom radius selection                      |              12 | Test incidents inside, outside, and on a selected radius boundary. Confirm that map markers and crime summaries use the same selected records.                         |

The estimated effort for Goal 3 is **38 hours**, consisting of 10 hours for Objective 3.1, 16 hours for Objective 3.2, and 12 hours for Objective 3.3.

### Integration Milestones and Planning Assumptions

The three goals depend on a shared SQLite database and Flask application. Goal 1 provides standardized crime records, Goal 2 calculates frequency summaries using those records, and Goal 3 displays the matching incidents through the interactive Leaflet map.

The first planned integration milestone is March 5, 2027, when the team expects to verify that the database, map, and initial analysis components use consistent crime records. The second milestone is March 19, 2027, when the team plans to verify that radius selection, combined filters, map markers, and frequency summaries work together correctly.

Verification will include automated acceptance-criteria tests, comparisons against known sample records, and a fresh-clone demonstration. These dates and the Goal 1 and Goal 3 hour estimates remain provisional until confirmed by their respective owners. The existing Goal 2 schedule remains unchanged.

Completion of the overall CPSC 491 timeline is tracked under [[task:#111]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/111).

## 7. AI Usage

The estimates below describe the portion of the named artifact's **initial draft** assisted by ChatGPT (OpenAI). They apply to the changes identified in each row. We do not have a measured percentage for the whole repository or for subsequent human revisions.

| Artifact | Assistance recorded | How the result was checked |
|---|---|---|
| Proposal prose | The earlier disclosures estimate approximately 100% AI-assisted initial wording for the named §2–§4 drafting changes, the Goal 2 expansion (#101) and the introduction revision (#105). ChatGPT drafted approximately 100% of the new wording under #107, including the proposed hours. It also helped draft the runnable-prototype description, design comparisons (#89), and Goal 1 expansion (#95). Their exact fractions were not recorded. | Claims were compared with the source notes, saved map export, implementation and related PRs. The §6 hours are planning estimates. Mike and the other owners must confirm their respective commitments. |
| Design figures | Both Mermaid diagrams in the Sprint 2 design change and their initial static exports were AI-assisted (approximately 100% of that initial figure set). | The repository harness checks the diagram files and links. The Word export requires a separate visual check of the rendered figures. |
| Goal 2 code and tests | ChatGPT drafted the date/time changes and regression tests for #18 and the selected-area summary changes and regression tests for #19. The PR disclosures document assistance for both changes. ChatGPT also drafted the initial chart code, tests and documentation proposed in [PR #109](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/109) (approximately 100% of that change). An exact percentage of the full prototype was not recorded. | The chart PR’s CI ran its three browser checks using SQLite fixture responses and an offline Leaflet stand-in. Tests compare known SQLite fixture records with expected counts, including repeated locations, missing categories and empty selections. The date/time change was also compared with counts from the saved snapshot. |

Alex approved the Goal 2 writing, frequency calculation, area statistics and introduction changes in [PR #102](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/102), [PR #103](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/103), [PR #104](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/104) and [PR #106](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/106). All four passed CI. These records establish which changes were reviewed and tested. The authors remain responsible for reviewing the final prose in their own words and checking the team-wide disclosure against their contributions before submission.

ChatGPT was used in assisting with drafting the Goal 1 and Goal 3 schedules under task #111, including proposed hours, dates, milestones, and verification criteria. These estimates require confirmation by the responsible team members. [[task:#111]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/111)

ChatGPT (OpenAI) drafted approximately 100% of the initial wording and verification table for the final Goal 2 expansion in §4. The evidence was checked against the Flask route, the selected-area guide, and the existing fixture assertions. The authors will review the wording and an independent teammate will check the technical claims before merge.

## 8. References

- [1] City of Costa Mesa, “PoliceIncidents (MapServer),” ArcGIS REST Services Directory.
https://apps.costamesaca.gov/gis1/rest/services/PoliceIncidents/MapServer
Accessed: October 20, 2026.

- [2] City of Fullerton, “Fullerton Police Calls for Service.”
https://www2.cityoffullerton.com/webdata/apps/cfs/
Accessed: October 20, 2026.

- [3] Anaheim Police Department, “Community Crime Map.”
https://pd.anaheim.net/280/Community-Crime-Map
Accessed: November 28, 2026.

- [4] LexisNexis Risk Solutions, “Crime Analytics and Mapping.”
https://risk.lexisnexis.com/law-enforcement-and-public-safety/crime-analytics-and-mapping
Accessed: October 20, 2026.

- [5] Anaheim Crime, “Anaheim crime records,” independent public data site.
https://anaheimcrime.com/
Accessed: November 28, 2026.

- [6] U.S. Census Bureau, “Geocoding Services API,” description of address-range matching.
https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
Accessed: November 29, 2026.
