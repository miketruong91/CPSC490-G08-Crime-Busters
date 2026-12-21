# Project Proposal — Interactive Crime Map and Database

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 08 — Crime Busters** · Sponsor: independent
Authors: Reyes, Alex (alexreyes1-ctrl), Chavez, Julian (jmbchavez), Truong, Mike (miketruong91), Yonnas, Adonay (Abreezy2)
Repository: https://github.com/miketruong91/CPSC490-G08-Crime-Busters
Date: 2026-10-20
---

## 0. Abstract

Crime happens everywhere, in every community. Access to crime data can help residents stay aware of and understand what's happening in the community. Though the data could easily  to be accessed through specific police websites that data isn’t always shown in a way that’s easy for the public to visualize. The purpose of this project is to create an interactive app that organizes publicly available crime incident data to a map. With that data, it allows the users to search for and view reported incidents of crime within an area. By showing the data through an interactive map, users can gain a better understanding of reported crime activity in their community. This can help users stay more informed about the crime happening in the areas that matter to them.
Our project has three main objectives. The first is to collect as much publicly available crime data from all possible and credible sources and organize it in a database. The second is to provide users with statistics and other useful information that can help with identifying possible patterns in crime activity. The third is to integrate an interactive map that allows users to explore incidents within a city. The outcome is a functional application that combines these three goals into one.
This proposal outlines what we plan to accomplish with Crime Busters and how we intend to develop the application. Our main focus is to make public crime information easier to access and understand by giving users the ability to search, filter, and view reported incidents on a map. To keep our project organized, we have broken down our goals into epics and user stories that will guide our work throughout each sprint. As we continue developing the application, we will test our features, identify areas that need improvement, and make changes as needed.

## 1. Introduction

One of the main motivations behind Crime Busters is the difference between making information publicly available and making it easy to understand. Though many public websites provide sites to crime-related records, users need to use multiple websites because of the many numbers of sites per city. Also users may need to interpret unfamiliar terminology and format. These steps can make it difficult for someone without experience in data analysis or geographic information systems to answer questions about their community. Our project aims to make this process easier by providing an interface that combines an interactive map with organized crime records and descriptive statistics.

The audience we are making this application for are individuals who wants to keep up about reported crime activity in their communities or other areas they are intrested in. This is not to show the safety of different cities around the world. People may be interested in learning more about the types of crimes reported near their homes, schools, workplaces. However, users should not need an understanding in database queries, data normalization, or geographic distance calculations to use the application. The difficult technical processes should be handled under the hood by the system while the interface provides understandable controls and results.

For example, a resident wants to look at the reported activity around a public library. Instead of reviewing an entire city's records, the user could select the area around the park and narrow the results to categories relevant to the library. The interactive map will provide the where and when records were reported, while the statistical summaries will explain how frequent different categories appear within the selected area. 

Another motivation for the project is the importance of transparency when presenting public crime information. A map containing many markers can create the impression that one city has more crime than another city with fewer markers. There are differences in reporting practices, population, geographic coverage, and available records may contribute to this appearance. Our goal for this app is to make it clear that the number of reported incidents doesn't necessarily mean that the city is safe or not.

Crime Busters brings together three public samples from Orange County, California. The database holds 19 Costa Mesa burglary-related calls for service, 96 Fullerton calls for service, and 255 Anaheim incident records. The Costa Mesa sample covers one category. The Fullerton sample data covers November 23–24, 2026, while the Anaheim sample data covers September 18–25, 2026. These differences matter even for a simple comparison. Anaheim contributes the largest number of records to this database, but the cities were observed for different lengths of time and the sources counted different kinds of events. A ranking of the three data sets would tell a user very little about the relative safety of the cities especially since they are sample data from three cities. The [source evaluation](../docs/source-evaluation.md) documents the two added samples. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

Our current Flask application reads the standardized records from SQLite and displays them on a Leaflet map. Users can filter the results by city and crime category and click on a marker to see more information about what was reported at that location. Some points represent a reported block or intersection. Seventeen records have no usable coordinates and stay in the database, where they remain available for checks on the import. Some of the locations shown on the map are also approximate because the original records only provide a block or intersection rather than an exact address.

Some of the locations shown on the map are approximate because the original records only provide a block or intersection rather than an exact address. This can affect the accuracy of a radius search, especially when a marker is close to the edge of the raidus. For example, an incident may be recorded somewhere along a street, but the coordinates assigned to that record may represent a different point along the same street. Depending on the radius selected by the user, the assigned location could fall outside the search area even though the actual incident occurred inside it, or the other way around.

Records without coordinates introduce another problem because the application has no geographic position to use when placing them on the map. Rather than assigning these records an inaccurate location or removing them entirely, we retain them in the database. This allows us to preserve the original information while excluding records that cannot participate in geographic searches.

On the Flask page a reader can choose the center and radius, narrow the selection by city and category, and see how many records meet those conditions. A time-of-day control is planned. The same selection should supply the map, the total, and the breakdowns. The team can test that claim on a small set of records with known locations and times before interpreting a result from a city sample. Although these features make it easier to explore crime information, the results are still limited by the data available to the application. [[task:#105]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/105)

One of these limitations is that Crime Busters uses previously collected records rather than live police information. Crime Busters initially operates using saved datasets rather than continuously updated police information. A record displayed on the map represents information collected from a particular source and reporting period. It doesn't show incidents that are currently occurring or that the surrounding area presents an immediate danger. Communicating the coverage of the available data will help users interpret results within their appropriate context.

The scope of the project is intentionally limited to collecting, organizing, displaying, and analyzing publicly available records. This application is not intended to replace emergency services or official police reporting systems.

Another reason why we chose this project is that it allows us to apply what we have learned throughout our computer science courses. There are several different parts of the application that we need to develop and bring together. We need a database to store the crime records, a backend to retrieve and process the data, and a frontend that allows users to interact with the map. One of the challenges for our team is making sure that these parts work together correctly. For example, when a user changes a filter on the map, both the markers and the statistics should update to reflect the new results.

Having a working map alone does not mean that we have accomplished everything we set out to do. We also need to make sure that the information being displayed matches the records in our database and that users can easily understand their search results. Before going further into the design of our application, we looked at existing crime mapping applications and public data services to see how they handle some of the same problems we are trying to solve.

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

**Comparison of data accessibility.** There are many different methods that exist to provide information relating to crime. Some provide information relating to a particular city while others organize information according to areas of interest particular to the owner. Both exist for the same reason but address different aspects of the problem that Crime Busters is trying to solve.

For example, the Costa Mesa Police Incidents service [1] presents information through geographical data layers. As mentioned earlier, having  defined records allows information to be processed automatically rather than requiring users to enter information manually. However, before combining information from different layers, it is important to understand what each layer contains and what its records represent.

Another aspect is the value of keeping the informatin from the original crime records. An example of this is shown by Fullerton's Calls for Service viewer [2]. For example, a call identifier, description, and reported location provide useful information that may be lost if all records are reduced to a general crime category and geographic location. Crime Busters takes into consideration both the standardized information required by the application and the original information needed to understand each record.

**Comparison of geographic visualization.** As shown by Community Crime Map [3], [4], users can specific areas rather than having to look through records from an entire city. This feature is relevant to Crime Busters because one of its main objectives is to allow users to investigate areas that are of interest to them.

Other crime mapping applications already allow users to search within a specific area. Our goal with Crime Busters is to learn how we can bring this feature together with our own database and statistical analysis. By building these features ourselves, we can better understand how they work together and make improvements as we continue developing the application.

While geographic information shows where activity was reported, it does not always provide enough information to answer questions about how frequently certain activities were reported. For example, users may need to click on a marker to find out that multiple records are associated with the same location. Providing statistical information alongside the map can help users better understand the records within their selected area.

**Comparison of statistical information.** As mentioned earlier, the Anaheim Crime website [5] also groups and summarizes crime information. Their summaries are useful because they allow users to understand the types of reported activity without having to review every individual record themselves.

Different sources may provide statistics that cover different dates or types of crimes. Some information may be more up to date than others. For Crime Busters, the statistics should be based on what the user is searching for. For example, if a user wants to view burglary-related records in a certain area, the statistics should only include records that match that search.

We also need to make sure that the statistics we provide to the user are correct. Since we are splitting the application into smaller components, it should be easier to identify where a problem occurs. If one category has more records than we expected, we can check whether the issue came from collecting the data, filtering the records, or calculating the statistics.

**Geographic accuracy and interpretation.** As explained by the Census Geocoder [6], matching an address to a geographic position doesn't tell us where a specific event took place. This becomes an issue when crime records only provide a street block or intersection rather than a complete address.

It is important to note that not all locations have exact coordinates and Crime Busters can still compute distances even with imprecise locations. Users should be aware that some locations that are seemingly close to the computation radius might actually be at the other end of a street block.

**Relationship to the proposed project.** A said above there are many method used to get and give crime information. Crime Busters takes the aspects from the examples above to demonstrate different ways in which crime information can be collected, organized, and made available to the public. Crime Busters takes elements from these systems and incorporates them into an application with a smaller scope suitable for our capstone project. We do not initially intend to provide the same geographic coverage, frequency of updates, or number of features as established crime mapping applications.

Instead, our project focuses on how the collected data is processed and how it relates to the information presented to users. Using a saved local dataset allows our team to repeat searches, examine individual records, and compare the results with what we expect. Through this process, we can determine whether the application meets our goals and objectives before considering additional data sources, features, or deployment options.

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

**Architectural organization.** The architecture of Crime Busters is divided into four main components, data preparation, database, application and user interface. Although these components operate together to provide the application functionality, separating their responsibilities allows the development team to evaluate and modify individual parts of the system without unnecessarily affecting the remaining components.

The separation is particularly important because the three project goals depend on different technical responsibilities. Goal 1 establishes the information available to the application, Goal 2 provides methods for analyzing selected records, and Goal 3 presents the information through an interactive geographic interface. The architecture provides a common structure through which these responsibilities can be integrated.

**Data preparation.** Data preparation is converting information obtained from public sources into a type that the application can handle. Since the available sources don't necessarily provide the same fields or formats, their original records cannot be assumed to be directly compatible with the map and analysis components.

Separating data preparation from user interaction also establishes a distinction between maintaining the dataset and querying the dataset. A team member responsible for maintaining the information can evaluate and process a source before making its records available to the application. During the next semester, we plan to explore the use of AI to assist with collecting and organizing crime data from different sources. We are already expanding the number of cities in our database,  so manually gathering and reviewing records is gonna be very time consuming. Using AI could help reduce some of this workload, although our team would still need to verify the data before adding it to the database.

This separation allows the application to use an existing database even when an original data provider is temporarily unavailable. However, it also introduces the responsibility of maintaining information about the age and coverage of the stored records.

**Database.** SQLite is used to store information and provide access to it for an application. Furthermore, by using a single database, neither the analysis nor mapping parts of the system need to store their own set of crime data.

If both the analysis and mapping parts of the system used their own databases then there was a risk that the analysed data would not match that shown on the mapping part – and thus mislead users. Using a common database minimises such risks and provides a single point to which both can refer to confirm how the application works – as both refer to the same database and data.

After data has been processed and stored, the application can access the standardised data without analysing the original data fields (as defined by the data source) each time. Thus the database also separates the processing undertaken relating to specific data sources (during data import) from that which is required to support the application.

**Backend application component.** Flask provides the communication layer between the database, application logic, and browser interface. It receives requests from the browser, retrieves information from SQLite, and returns information needed by the frontend. This organization allows database access and application processing to remain separate from the presentation code.

The backend provides an appropriate location for validating search inputs and coordinating geographic selection with frequency calculations. Establishing common selection logic is important because different parts of the application must agree on which records satisfy a user's search.

The backend also provides an integration point for future functionality. Additional filters or summary calculations can be introduced through the application logic while retaining the established relationship between the browser and the stored records. Changes to this relationship should be documented so that the frontend and backend continue to interpret requests and responses consistently.

**Frontend presentation component.** The browser-based interface is responsible for presenting information and receiving user input. Leaflet provides the geographic interaction capabilities, while HTML, CSS, and JavaScript provide the surrounding controls and presentation structure.

The frontend should communicate the current state of the application clearly. This includes the active geographic selection, selected filters, displayed markers, and associated summaries. When the user changes a search criterion, the application must distinguish between the previous result and the result produced by the updated criteria.

The frontend should not be responsible for independently reconstructing information that has already been calculated by the backend. Maintaining separate implementations of the same selection or calculation could produce inconsistencies if one component is modified without updating the other.

**System boundaries and external dependencies.** The system context diagram identifies the responsibilities that belong to Crime Busters and the interactions that occur outside its immediate control. Public data providers supply information used by the preparation component, while the user interacts with the browser interface. The external basemap service provides geographic context for the displayed records.

These external systems have different responsibilities from the Crime Busters application. A public data provider is responsible for publishing its available records, but Crime Busters is responsible for documenting how those records are processed and interpreted. Similarly, the basemap provider supplies geographic imagery or map tiles, while Crime Busters determines which incident records are displayed.

The separation of these dependencies supports troubleshooting. If the basemap cannot be loaded, the problem may involve network availability rather than the stored crime records. If an incident cannot be retrieved, the development team can examine the database and backend independently of the external mapping service.

The overall architecture therefore establishes a division of responsibilities that supports incremental development. Each component has a defined purpose, but the complete application must be evaluated through integration checks that confirm information remains consistent as it passes between components.

### Data flow and radius search

The import path validates and normalizes source records before storing accepted records in SQLite. Missing values and conflicting records are handled under format v1. In the proposed search path, the browser passes the user's criteria to Flask. Flask retrieves candidate records from SQLite and sends matching records to Leaflet. This separation makes a saved input reusable across searches. See [[task:#69]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/69) and [PR #71](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/71).

![Public records pass through Python import and normalization into SQLite. Flask queries SQLite and returns matches to the Leaflet map.](../docs/design/diagrams/data-flow.png)

*[Figure 4 — Proposed data flow from source snapshot to map](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/develop/docs/design/data-flow.md).*

**Data preparation and application execution.** The data flow shown in Figure 4 can be divided into two main stages. The first stage prepares information for use by the application, while the second stage retrieves and processes the prepared information in response to user interactions. Separating these stages allows the team to establish the correctness of the stored information before evaluating the behavior of the interactive application.

During preparation, records obtained from evaluated public sources are processed into the standardized format and loaded into the database. The result of this stage is a collection of records that can be retrieved using a consistent structure. Records with missing information may remain available in storage even when they cannot participate in particular application features.

During application execution, the browser communicates the user's search criteria to the backend. These criteria determine which available records are relevant to the requested operation. The backend then coordinates record retrieval, geographic selection, and descriptive analysis before returning the information needed by the browser.

**Consistency between components.** A central consideration in this workflow is maintaining the identity of the selected records throughout the application. The geographic representation and statistical representation serve different purposes, but they should describe the same selection. When multiple records share one geographic point, their visual representation may be grouped, while their individual identities remain relevant to the statistical results.

For example, consider a hypothetical search that returns five records located at three distinct geographic points. The map may present three markers, but the total number of selected records should remain five. If the user subsequently selects a category containing only two of those records, the updated geographic and statistical representations should both reflect the narrower selection.

This example demonstrates why integration testing cannot rely exclusively on checking the number of visible markers. Verification must also examine the underlying records, their associated details, and the summaries calculated from them.

**Request and response behavior.** The proposed search workflow must establish a consistent interpretation of the user's input. Geographic coordinates, distance units, and optional filters should have clearly defined meanings at the communication boundary between the frontend and backend. The absence of an optional filter should also have a documented interpretation so that different components do not apply conflicting default values.

A valid search that returns no matching records should be distinguished from a request that cannot be processed. An empty selection is a meaningful result indicating that no available records satisfy the provided criteria. A failed request indicates that the application was unable to establish the result. Presenting both situations identically could cause a user to incorrectly interpret a technical failure as an absence of reported activity.

Another consideration is the sequence of requests generated during interaction. A user may change search criteria several times before an earlier request finishes processing. The proposed interface should prevent an older result from replacing information associated with a more recent selection. This behavior should be evaluated during integration because it involves communication between the browser and backend rather than an isolated calculation.

Documenting the expected flow of information provides a basis for investigating errors across the system. If a displayed summary does not match the selected records, the team can inspect the search criteria, retrieved records, calculated results, and final presentation in sequence. This supports a more systematic approach to identifying the component responsible for an inconsistency.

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

A user who selects an area on the map should be able to answer two questions about the records inside it. How many records match the selection, and how do those records break down by reported type, date and hour? The unit of analysis is one source record. A single marker can open a popup containing several calls from the same block. Counting markers would make a block with five calls look the same as a block with one. The [Goal 2 specification](../docs/specs/crime-pattern-analysis.md) therefore requires the map, totals and charts to use the same selected records. This Preview documents the analysis and its verification under [[task:#101]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/101).

#### Defining the selected area

The current Leaflet page filters by source city and reported type, groups the matching records at their mapped locations and shows both a record count and a location count. The three-city snapshot contains 370 records. Of these, 353 have mapped positions at 310 locations. The remaining 17 have no mapped position, so a radius search cannot determine whether they fall inside the circle. Coverage also varies by source. Fullerton contributes 96 calls for service, of which 88 have mapped positions. Even a circle covering every mapped Fullerton call would tell the user nothing about the locations of the other eight. The [prototype setup and coverage report](../prototype/README.md) gives the corresponding figures for each city.

The [area filter](../prototype/area_filter.py) accepts a center in decimal degrees and a radius in miles. It computes great-circle distance with the Haversine formula and includes a record when the distance is less than or equal to the radius. A zero-mile radius can therefore select multiple records if their stored coordinates coincide with the center. Records with unusable coordinates are skipped. An invalid center or a negative radius raises an error, which lets the application distinguish an invalid request from a valid search with zero matches. For approximate block locations, membership in the circle describes the position assigned to the record. A call near the boundary may have occurred on another part of the block. [[task:#17]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/17)

#### Counting records by type and time

The [frequency module](../prototype/crime_frequency.py) accepts the selected records and returns a total plus counts by type, calendar date and hour of day. Each record contributes once to the total. A missing type leaves that record out of the category counts. When a valid date is supplied with an unusable time, the date still contributes to its day, and the hour remains unknown. Two calls at 09:15 on Monday and 09:05 on Tuesday contribute to different dates and the same 09:00 hour bucket. The hour distribution answers when during the day records tend to appear in this sample. Comparing cities also requires attention to the reporting periods and to whether the source describes a call for service or a reported incident. [[task:#18]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/18)

The map API returns the SQLite fields `incident_date` and `incident_time`. The frequency module reads each component independently. In the saved three-city map snapshot, all 353 mapped records contributed to the daily counts, while 107 had usable times and contributed to the hourly distribution. An hour with few records must therefore be interpreted in light of missing times. A Flask integration test retrieves records from a temporary SQLite database, applies a radius and checks the selected total, type, date and hour. The team still needs to decide how to compare sources with different reporting timezones and whether particular analyses should exclude canceled calls.

#### Verifying the summary and chart

The [existing frequency tests](../prototype/test_crime_frequency.py) supply a small example that a reviewer can check by hand. In a two-mile search centered at 33.84, −117.91, three synthetic records fall inside the circle and a fourth, a burglary, falls outside. The expected result is three records, comprising two thefts and one assault. Two records fall on October 19 and one on October 20. The hour counts are two at 09:00 and one at 21:00. Two of the selected records share coordinates. An implementation that counts only distinct locations would report two and fail this example. Separate [area-filter tests](../prototype/test_area_filter.py) exercise the boundary, a zero radius, invalid input and missing coordinates.

For the planned browser check, a reviewer will start with a known selection, open the grouped markers and compare the source records in their popups with the displayed total and category counts. Changing the city, type or radius should update the markers, summary and chart together. An empty selection should clear the previous chart and report zero matching records. A selection containing records with missing types should retain them in the total and explain the difference between the total and the sum of the category bars. The Flask page now uses the map center and a radius in miles to select the records shown in its grouped markers and frequency table. The table includes records with missing types in an unclassified row. The [selected-area statistics guide](../docs/crime-statistics-visualization.md) gives the steps to reproduce the selection and its SQLite acceptance checks. A horizontal bar beside each category count shows its share of the selected records. The full scale represents the selected total, including unclassified records. Applying a new area or filter recalculates the scale. The chart regression checks the displayed numbers and bar values using SQLite selections with known record IDs. A measurable response-time target remains open. [[task:#19]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/19), [[task:#20]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/20)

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
| Jan 25–Feb 5       | 1.1 — Review and verify public crime datasets ([story:#4](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/4)) |               6 | Confirm source availability, supported fields, coverage periods, and data limitations.                                 |
| Feb 8–19           | 1.2 — Validate and normalize crime records ([story:#5](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/5))    |              10 | Test field standardization, missing-value handling, duplicate detection, and consistency across multiple datasets.     |
| Feb 22–Mar 5       | 1.3 — Verify SQLite storage and retrieval ([story:#28](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/28))   |              10 | Confirm correct database imports, record counts, query results, and handling of invalid records using automated tests. |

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
| Jan 25–Feb 12      | 3.1 — Interactive map markers and incident details ([story:#13](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/13)) |              10 | Verify that markers display the correct incident information, selecting a marker opens its details, and multiple incidents at the same location are handled correctly. |
| Feb 15–Mar 5       | 3.2 — Search and combined filters ([story:#21](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/21))                  |              16 | Test city, crime type, date, and time filters individually and in combination. Verify that the displayed markers match the expected database results.                  |
| Mar 8–19           | 3.3 — Custom radius selection ([story:#22](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/22))                      |              12 | Test incidents inside, outside, and on a selected radius boundary. Confirm that map markers and crime summaries use the same selected records.                         |

The estimated effort for Goal 3 is **38 hours**, consisting of 10 hours for Objective 3.1, 16 hours for Objective 3.2, and 12 hours for Objective 3.3.

### Integration Milestones and Planning Assumptions

The three goals depend on a shared SQLite database and Flask application. Goal 1 provides standardized crime records, Goal 2 calculates frequency summaries using those records, and Goal 3 displays the matching incidents through the interactive Leaflet map.

The first planned integration milestone is March 5, 2027, when the team expects to verify that the database, map, and initial analysis components use consistent crime records. The second milestone is March 19, 2027, when the team plans to verify that radius selection, combined filters, map markers, and frequency summaries work together correctly.

Verification will include automated acceptance-criteria tests, comparisons against known sample records, and a fresh-clone demonstration. These dates and the Goal 1 and Goal 3 hour estimates remain provisional until confirmed by their respective owners. The existing Goal 2 schedule remains unchanged.

Completion of the overall CPSC 491 timeline is tracked under [[task:#111]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/111).

## 7. AI Usage

The estimates below describe the portion of the named artifact's **initial draft** assisted by ChatGPT (OpenAI). They apply to the changes identified in each row. We do not have a measured percentage for the whole repository or for subsequent human revisions.

The team used ChatGPT (OpenAI) to assist with proposal writing, technical documentation, system design, and prototype development. The percentages below are approximate estimates based on AI-assisted drafts, manual revisions, and disclosures recorded in our pull requests. They do not represent exact measurements of AI-generated content.

### Proposal Writing

| Artifact | Written by | AI-assisted share | What the assistant did |
|---|---|---:|---|
| §0 — Abstract                      | Julian Chavez                          |                       ~30% | Revised wording and grammar.                                      |
| §1 — Introduction and Related Work | Alex Reyes, Mike Truong, Julian Chavez |                    ~70–80% | Expanded and reorganized paragraphs and comparisons.              |
| §2 — Goals and Objectives          | Alex Reyes, Mike Truong                |  ~100% of drafting changes | Assisted with objective wording and explanations.                 |
| §3 — Proposed Approaches           | Mike Truong                            |     ~100% of initial draft | Drafted approaches and alternatives.                              |
| §4 — Environment and Architecture  | Mike Truong, Julian Chavez             |                    ~75–80% | Expanded environment and architecture descriptions.               |
| §4 — Data Flow                     | Julian Chavez                          |                    ~85–90% | Expanded explanations of data processing and system interactions. |
| §4 — Design Decisions              | Julian Chavez                          |                        TBD | Drafted technology comparisons and trade-offs.                    |
| §4 — Goal 1 Requirements           | Alex Reyes                             |                        TBD | Expanded data collection and database requirements.               |
| §4 — Goal 2 Requirements           | Mike Truong                            | ~100% of initial expansion | Drafted analysis requirements and verification examples.          |
| §5 — Project Outcomes              | Mike Truong                            |                        TBD | Documented the prototype and demonstration.                       |
| §6 — Goal 1 and Goal 3 Timeline    | Julian Chavez                          |     ~100% of initial draft | Assisted with schedules, hours, and milestones.                   |
| §6 — Goal 2 Timeline               | Mike Truong                            |     ~100% of initial draft | Drafted schedules and acceptance checks.                          |
| §7 — AI Usage                      | Mike Truong, Julian Chavez             |                        TBD | Organized and documented AI usage.                                |

### Specifications and Design Documentation

| Artifact                                | Written by    |      AI-assisted share | What the assistant did                              |
| --------------------------------------- | ------------- | ---------------------: | --------------------------------------------------- |
| `docs/specs/crime-data-foundation.md`   | Alex Reyes    |                    TBD | Drafted data foundation requirements.               |
| `docs/specs/crime-pattern-analysis.md`  | Mike Truong   |                    TBD | Drafted crime analysis requirements.                |
| `docs/specs/crime-map.md`               | Julian Chavez | ~100% of initial draft | Drafted requirements and acceptance criteria.       |
| `docs/design/architecture.md`           | Mike Truong   | ~100% of initial draft | Drafted architecture documentation and diagrams.    |
| `docs/design/system-context.md`         | Mike Truong   | ~100% of initial draft | Drafted system context documentation and diagrams.  |
| `docs/design/data-flow.md`              | Adonay Yonnas |                    TBD | Assisted with data flow documentation and diagrams. |
| `docs/design/radius-search-sequence.md` | Adonay Yonnas |                    TBD | Assisted with the radius-search sequence diagram.   |
| `docs/design/crime-database-er.md`      | Alex Reyes    |                    TBD | Assisted with database design and documentation.    |
| `docs/design/map-filters-wireframe.md`  | Alex Reyes    |                    TBD | Assisted with wireframe design and documentation.   |
| `docs/source-evaluation.md`             | Alex Reyes    |                    TBD | Assisted with source evaluation and limitations.    |

### Prototype and Implementation

| Artifact                       | Written by              |               AI-assisted share | What the assistant did                                    |
| ------------------------------ | ----------------------- | ------------------------------: | --------------------------------------------------------- |
| `prototype/schema.sql`         | Alex Reyes              |                             TBD | Assisted with database schema development.                |
| `prototype/normalize.py`       | Alex Reyes              |                             TBD | Assisted with crime data normalization.                   |
| `prototype/load_db.py`         | Alex Reyes              |                             TBD | Assisted with database loading and verification.          |
| `prototype/build_map_db.py`    | Alex Reyes              |                             TBD | Assisted with multi-city data integration.                |
| `prototype/app.py`             | Alex Reyes, Mike Truong |                             TBD | Assisted with Flask routes and search integration.        |
| `prototype/area_filter.py`     | Mike Truong             |                             TBD | Assisted with radius filtering and distance calculations. |
| `prototype/crime_frequency.py` | Mike Truong             | ~100% of initial implementation | Drafted crime frequency calculations.                     |
| `prototype/README.md`          | Alex Reyes              |                             TBD | Assisted with prototype setup and demo instructions.      |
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
