# Project Proposal — Interactive Crime Map and Database

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 08 — Crime Busters** · Sponsor: independent
Authors: Reyes, Alex (alexreyes1-ctrl), Chavez, Julian (jmbchavez), Truong, Mike (miketruong91), Yonnas, Adonay (Abreezy2)
Repository: https://github.com/miketruong91/CPSC490-G08-Crime-Busters
Date: 2026-12-20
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

Some of the locations shown on the map are approximate because the original records only provide a block or intersection rather than an exact address. This can affect the accuracy of a radius search, especially when a marker is close to the edge of the radius. For example, an incident may be recorded somewhere along a street, but the coordinates assigned to that record may represent a different point along the same street. Depending on the radius selected by the user, the assigned location could fall outside the search area even though the actual incident occurred inside it, or the other way around.

Records without coordinates introduce another problem because the application has no geographic position to use when placing them on the map. Rather than assigning these records an inaccurate location or removing them entirely, we retain them in the database. This allows us to preserve the original information while excluding records that cannot participate in geographic searches.

On the Flask page a reader can choose the center and radius, narrow the selection by city and category, and see how many records meet those conditions. A time-of-day control is planned. The same selection should supply the map, the total, and the breakdowns. The team can test that claim on a small set of records with known locations and times before interpreting a result from a city sample. Although these features make it easier to explore crime information, the results are still limited by the data available to the application. [[task:#105]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/105)

One of these limitations is that Crime Busters uses previously collected records rather than live police information. Crime Busters initially operates using saved datasets rather than continuously updated police information. A record displayed on the map represents information collected from a particular source and reporting period. It doesn't show incidents that are currently occurring or that the surrounding area presents an immediate danger. Communicating the coverage of the available data will help users interpret results within their appropriate context.

The scope of the project is intentionally limited to collecting, organizing, displaying, and analyzing publicly available records. This application is not intended to replace emergency services or official police reporting systems.

Another reason why we chose this project is that it allows us to apply what we have learned throughout our computer science courses. There are several different parts of the application that we need to develop and bring together. We need a database to store the crime records, a backend to retrieve and process the data, and a frontend that allows users to interact with the map. One of the challenges for our team is making sure that these parts work together correctly. For example, when a user changes a filter on the map, both the markers and the statistics should update to reflect the new results.

Having a working map alone does not mean that we have accomplished everything we set out to do. We also need to make sure that the information being displayed matches the records in our database and that users can easily understand their search results. Before going further into the design of our application, we looked at existing crime mapping applications and public data services to see how they handle some of the same problems we are trying to solve.

### 1.1 Related Work

**Costa Mesa and Fullerton.** Costa Mesa's ArcGIS service organizes police calls into layers by category and recent time window [1]. It is a good starting point for a resident who knows which city and category to inspect. It also makes the choice of input explicit for our project. The saved Costa Mesa sample comes from the burglary layer, so a search of that sample could say nothing about how often traffic calls occurred. Fullerton's city-hosted Calls for Service viewer takes the call as its starting point [2]. The team's saved tables include a call identifier, description, reported location and timestamp. The identifiers proved useful when the same call appeared in overlapping tables. Four repeated entries could be removed without guessing whether two similar descriptions referred to the same event. Fullerton's block and intersection descriptions pose a different problem. Before a call can participate in the library search, the project must document how that description became a point and how precise the point is.

**Anaheim Crime.** The independent Anaheim Crime site lets a reader filter incident records, see category totals, and inspect the published location of an individual case [3]. Its snapshot also illustrates the limits of those views. The site identifies the dates its incident feed covers and explains that usable coordinates are absent for these records. The team imported its September incident records separately from the annual statistics presented on the site. Adding an annual total to individual cases would mix two units of observation and distort every subsequent count. The prototype uses documented approximate locations where a match is available and retains the reported location for inspection. The [map coverage notes](../docs/multi-city-map.md) describe which records could be placed. The team obtained the sample through the independent site and has yet to verify it against the upstream city records.

**LexisNexis Community Crime Map.** LexisNexis describes a public service that lets residents browse agency-supplied records on a map or in a grid and subscribe to neighborhood activity reports [4]. Anaheim Police directs residents to this platform and describes a search by radius around a home, school or office, with filters for date and incident type [5]. A resident could already use that search for the library example. The neighborhood report addresses a recurring need that a saved class snapshot cannot meet. Our project draws on the connection between a geographic view and its underlying records. For the library question, our contribution is a reproducible answer for a specified input. A reviewer can load the same saved records, choose a known center and distance, identify the expected record IDs, and check whether the marker details and frequency totals account for those IDs. This also gives the reviewer a way to explain a discrepancy, such as two records sharing one point or a dated record having no published hour.

The four tools answer different parts of the library search. The Census Geocoder estimates a point along a matched address range [6]. A point derived from a reported block therefore carries uncertainty at the edge of a small search circle.

| Tool or source | Strength for this question | Limitation for interpreting a count |
|---|---|---|
| Costa Mesa Police Incidents [1] | The layer identifies the dispatch category and reporting window. | The saved burglary layer cannot answer questions about categories outside it. |
| Fullerton Calls for Service [2] | A call ID and timestamp let us identify repeated listings of the same call. | A block or intersection gives an approximate location. A dispatch label alone cannot establish an offense. |
| Anaheim Crime [3] | Case identifiers and published sample dates make a category total reproducible. | The saved cases lack coordinates and times of day. Only cases with a documented location match can enter a radius count. |
| Community Crime Map [5], [4] | A resident can search around an address, set filters and subscribe to updates. | Repeating a query against a changing feed can return different records. Testing a specific count requires a dated input. |

**Comparison of data accessibility.** There are many different methods that exist to provide information relating to crime. Some provide information relating to a particular city while others organize information according to areas of interest particular to the owner. Both exist for the same reason but address different aspects of the problem that Crime Busters is trying to solve.

For example, the Costa Mesa Police Incidents service [1] presents information through geographical data layers. As mentioned earlier, having  defined records allows information to be processed automatically rather than requiring users to enter information manually. However, before combining information from different layers, it is important to understand what each layer contains and what its records represent.

Another aspect is the value of keeping the informatin from the original crime records. An example of this is shown by Fullerton's Calls for Service viewer [2]. For example, a call identifier, description, and reported location provide useful information that may be lost if all records are reduced to a general crime category and geographic location. Crime Busters takes into consideration both the standardized information required by the application and the original information needed to understand each record.

**Comparison of geographic visualization.** As shown by Community Crime Map [5], [4], users can specific areas rather than having to look through records from an entire city. This feature is relevant to Crime Busters because one of its main objectives is to allow users to investigate areas that are of interest to them.

Other crime mapping applications already allow users to search within a specific area. Our goal with Crime Busters is to learn how we can bring this feature together with our own database and statistical analysis. By building these features ourselves, we can better understand how they work together and make improvements as we continue developing the application.

While geographic information shows where activity was reported, it does not always provide enough information to answer questions about how frequently certain activities were reported. For example, users may need to click on a marker to find out that multiple records are associated with the same location. Providing statistical information alongside the map can help users better understand the records within their selected area.

**Comparison of statistical information.** As mentioned earlier, the Anaheim Crime website [3] also groups and summarizes crime information. Their summaries are useful because they allow users to understand the types of reported activity without having to review every individual record themselves.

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

**Architectural organization.** 
The architecture of Crime Busters is divided into four main components: data preparation, database, backend application, and user interface. Although these components operate together to provide the application functionality, separating their responsibilities allows the development team to evaluate and modify individual parts of the system without unnecessarily affecting the remaining components.

The separation is particularly important because the three project goals depend on different technical responsibilities. Goal 1 establishes the information available to the application, Goal 2 provides methods for analyzing selected records, and Goal 3 presents the information through an interactive geographic interface. The architecture provides a common structure through which these responsibilities can be integrated.

**Data preparation.** 
Data preparation is converting information obtained from public sources into a type that the application can handle. Since the available sources don't necessarily provide the same fields or formats, their original records cannot be assumed to be directly compatible with the map and analysis components.

Separating data preparation from user interaction also establishes a distinction between maintaining the dataset and querying the dataset. A team member responsible for maintaining the information can evaluate and process a source before making its records available to the application. During the next semester, we plan to explore the use of AI to assist with collecting and organizing crime data from different sources. We are already planning to expand the number of cities in our database, so manually gathering and reviewing records is gonna be very time consuming. Using AI could help reduce some of this workload, although our team would still need to verify the data before adding it to the database.

This separation allows the application to use an existing database even when an original data provider is temporarily unavailable. However, it also introduces the responsibility of maintaining information about the age and coverage of the stored records.

**Database.** 
SQLite is used to store information and provide access to it for an application. Furthermore, by using a single database, neither the analysis nor mapping parts of the system need to store their own set of crime data.

If both components used separate databases, there would be a risk that the statistics would not match the records shown on the map. This could happen if one of the databases was updated while the other was not. Using a common database for the two reduces this risk and gives our team a common set of records to refer to when testing the application. We still need to make sure that both components use the same search criteria.

Once the data has been processed and stored, the application can access the standardized records without having to deal with the original format of each source every time a search is performed since our database is designed to store records from different sources using the same set of fields. This separates the work involved in importing data from the work involved in retrieving and displaying it.

**Backend application.** 
Flask links the database to the web browser. It takes requests from browsers and then fetches relevant data from a SQLite database. The data is then sent back to browsers to allow them to view details relating to crimes – without having to go to the database.

Furthermore, the backend validates any search terms that users enter. For example, when users use a radius search option, the backend identifies which data entries lie within this area and sends them to another part of the system to ensure that both the analyzed data and mapped data correspond accurately.

Separating the system into a front- and backend also facilitates further extensions to our system. For instance, we can introduce extra search options such as specifying particular dates and times and perform further analysis without re-designing the system. Any alterations to the method that the front- and back-ends use to exchange information will be noted so that both continue to correctly process requests and send appropriate responses.

**Frontend interface.** Information is shown and users interact with an application using the front-end. Leaflet provides mapping functionality and HTML, CSS and JavaScript provide further controls and display.

The front-end should show key information relating to an application including which area has been selected (and any filter(s) applied), and which points and information have been shown. Where a user alters one or more search filters, the application should recognize both the original and new results.

The front-end should not re-process information which has already been processed by the back-end. Different versions of particular processing or selections may lead to discrepancies where one is altered and the other is not.

**System boundaries and external dependencies.** The system context diagram identifies the responsibilities that belong to Crime Busters and the interactions that occur outside its immediate control. Public data providers supply information used by the preparation component, while the user interacts with the browser interface. The external basemap service provides geographic context for the displayed records.

These external systems have different responsibilities from the Crime Busters application. A public data provider is responsible for publishing its available records, but Crime Busters is responsible for documenting how those records are processed and interpreted. Similarly, the basemap provider supplies geographic imagery or map tiles, while Crime Busters determines which incident records are displayed.

The separation of these dependencies supports troubleshooting. If the basemap cannot be loaded, the problem may involve network availability rather than the stored crime records. If an incident cannot be retrieved, the development team can examine the database and backend independently of the external mapping service.

The overall architecture therefore establishes a division of responsibilities that supports incremental development. Each component has a defined purpose, but the complete application must be evaluated through integration checks that confirm information remains consistent as it passes between components.

### Data flow and radius search

The import path validates and normalizes source records before storing accepted records in SQLite. Missing values and conflicting records are handled under format v1. In the proposed search path, the browser passes the user's criteria to Flask. Flask retrieves candidate records from SQLite and sends matching records to Leaflet. This separation makes a saved input reusable across searches. See [[task:#69]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/69) and [PR #71](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/71).

![Public records pass through Python import and normalization into SQLite. Flask queries SQLite and returns matches to the Leaflet map.](../docs/design/diagrams/data-flow.png)

*[Figure 4 — Proposed data flow from source snapshot to map](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/develop/docs/design/data-flow.md).*

**Data preparation and application execution.** Information is processed in two key phases. Firstly, information is prepared for use by an application and then, in response to user requests, appropriate information is obtained and analysed. By separating these processes, information can be verified prior to analysing how an application responds to user requests.

Information is obtained from assessed external sources and converted into a common format. This information is then stored in a database and may be accessed using a common method. Some information may continue to be stored even if it is not used by any given application function.

A user’s request is sent by their browser to a server where information is identified as being of relevance to that request. Appropriate information is then obtained, locations identified and analysed. The backend retrieves the relevant records from the database, determines which records fall within the selected area, and calculates the corresponding statistics.

**Consistency between components.** Both a geographical and summary view are used within this process – and both should reflect the same set of information. Where more than one record relates to the same geographical location then these may be displayed together. However, each record will still be recognised and contribute towards any summary information.

As an example, suppose that a search identifies five records relating to three separate geographical locations. A map view may show just three locations but there will still be five records identified. If the user then applies a category filter that matches only two of these records, both the map and statistical summary should reflect those two records.

As shown by this example, testing cannot depend solely on analysing how many map icons are displayed. Testing should also confirm which information (and related details) has been selected and the summaries produced from this information.

**Request and response behavior.** A search process should define how information (such as location and distance and any filters) is understood where the front and back ends interact. Where no filter is provided, there should also be a definition to ensure that different parts of a system do not use different default filters.

A search may return no results – which is a valid response to indicate that there are no records which meet the search requirements. Alternatively, a search may fail because the user entered invalid search criteria or because the application encountered an error. If these situations were presented in the same way as a search with no matching records, users might incorrectly assume that no crime records exist within their selected area. If these two scenarios were presented in the same way to users then they may mistakenly associate an invalid search with no information being returned.

Users may alter their search requirements and submit multiple searches – some of which may still be being processed. The search mechanism should avoid allowing an earlier search to override later information relating to updated search requirements. Again, this is an aspect which should be analysed when implementing a system as it relates to interactions between the browser and back-end and is not confined to any particular processing activity.

Defining how information flows allows problems to be analysed. For example, where a summary does not correspond to selected records, each stage – including search requirements, data obtained and derived information and the summary – can be analysed to help identify which part of a system has produced the disparity.

### Map and filters wireframe

Figure 5 shows how a user selects a center, applies radius and incident filters, and opens a matching marker in the detail panel. The [editable design and interaction notes](../docs/design/map-filters-wireframe.md) are tracked in [[task:#80]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/80).

![Proposed map page with filter controls, a search boundary, matching markers, an incident detail panel, and the no-results message](../docs/design/diagrams/map-filters-wireframe.png)

*Figure 5 — Proposed map and filters wireframe. The no-results state keeps the applied boundary and clears old markers.*

Figure 6 shows the original proposed behavior for radius searches. The original design proposed keeping the previous results visible when a search fails. However, the current implementation clears previous markers and hides the statistics when a new area search begins. If the search fails, an error message is displayed and users can retry the search. A successful search with no matching records displays a separate no-results message. Older requests are canceled to prevent previous results from replacing newer ones. The diagram illustrates distances in kilometers, while the current implementation uses miles. See [[task:#70]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/70) and [PR #71](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/71). [[task:#124]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/124)

![The browser sends a radius search to Flask, which validates the request and queries SQLite. The sequence shows matches, zero results, errors, and stale responses.](../docs/design/diagrams/radius-search-sequence.png)

*[Figure 6 — Proposed radius-search request and response sequence](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/blob/develop/docs/design/radius-search-sequence.md).*

### Goal 1 requirements and planned activities

Goal 1 establishes the data foundation used by the map and analysis components. Its purpose is to preserve the meaning of public records while converting differences in source structure into a consistent representation. A record must remain identifiable after normalization, storage, and retrieval. Missing or uncertain information must also remain visible so that later application features do not treat incomplete records as complete observations. Collection, standardization, and storage requirements are defined in the [Goal 1 specification](../docs/specs/crime-data-foundation.md).

#### Source evaluation and collection

Source evaluation begins with identifying the publisher, access method, available fields, coverage period, and known limitations. A source must provide enough information to support the intended application behavior, but public visibility alone does not establish that its records are suitable for every use. The team must also examine the meaning of the records, location precision, missing values, and any conditions affecting collection or redistribution. These decisions support the collection objective.

The current prototype uses an inspected response from Costa Mesa’s burglary-related layer 57. The saved sample contains 19 historical calls for service. These records represent reported calls rather than confirmed crime counts. A canceled call and a call requiring a report may have different meanings even when they appear within the same source layer. The application must preserve the available description and disposition rather than interpret every row as a confirmed burglary.

The [source evaluation document](../docs/crime-data-sources.md) records the inspected fields and limitations. The historical dates in the sample demonstrate why the application must examine record dates rather than assume that a source label describes the actual coverage period. The sample supports development and verification of the import workflow; its size does not establish a final minimum dataset requirement.

The prototype follows a saved-snapshot approach. A source response can be inspected and processed repeatedly without requesting new provider data during every map interaction. This makes it possible to compare normalization and database results against the same input. It also separates preparation failures from application searches: an unavailable provider does not have to interrupt exploration of records already loaded locally.

Source identification is tracked in [[task:#8]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/8), and verification of the required source fields is tracked in [[task:#9]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/9). Final source adoption, reuse terms, and refresh frequency remain unresolved. Anaheim and Fullerton have since been integrated through separate source-specific mappings. The combined snapshot and its limitations are described below. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

#### Standardized record structure

The standardization objective defines a shared representation between source collection and database storage. Without this representation, each downstream component would need to interpret provider-specific field names and missing-value conventions. The exchange format instead gives the importer, database loader, and later application features a common set of fields. This work supports the standardization objective.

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

This is an example and shows selected fields rather than all 17 exchange fields. The conversion rules are defined in [Standardized Crime Data Format](../docs/crime-data-format.md). [[task:#10]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/10) [[task:#11]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/11)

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

Schema and loading work are tracked in [[task:#32]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/32) and [[task:#35]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/35).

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

#### Reading the combined snapshot

Three sets of data were gathered for different reasons and cover different periods. Information from each source is summarised in Table 3 together with the number of records from that source which may be used for each type of analysis. As mentioned above, information can be added to the central store even if it cannot be categorised. Information is added to the geographical display only when both usable coordinates are available and will be analysed on an hourly basis only when a suitable time of day is also available.

*Table 3 — Usable records per source in the current snapshot.*

| Source | Records | With usable coordinates | With usable time of day |
|---|---:|---:|---:|
| Costa Mesa | 19 | 19 | 19 |
| Fullerton | 96 | 88 | 96 |
| Anaheim | 255 | 246 | 0 |
| All sources | 370 | 353 | 115 |

There are three numeric columns within the table which provide information to help answer three types of query: how many records there are for a particular source; how many have usable coordinates and can be checked against a defined search area; and how many contain suitable times for an hourly analysis. Of the 370 records held, only 115 contain suitable information regarding times of day, approximately 31%. Of the 353 records with usable coordinates, 107 contain suitable time information: 19 from Costa Mesa and 88 from Fullerton. These counts describe different requirements and should not be treated as interchangeable.

An hourly summary therefore covers less than one third of the stored records. Further, an hourly summary for any area of interest only includes information which has both suitable location and time information. Information should be structured so that subsequent processes identify these restrictions, rather than replacing non-existent hours with some default value. Treating a missing time as midnight would create a peak at hour zero that the sources did not report. [[task:#18]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/18)

Different periods are covered by the three samples. The Fullerton and Anaheim samples cover November 23–24 and September 18–25 respectively, both in 2026. The Costa Mesa sample includes past burglary-related calls from 2025. As mentioned above, when comparing these three sets of data, people will be comparing different time frames and types of records. To assist with this, information about the source, record type and date is included in the standardised data set. The foundation does not make the samples directly comparable; it supplies the fields that let a later analysis decide whether a comparison is justified. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

#### Tracing a record through the pipeline

Below is an example to illustrate how a record is modified at each stage. This is an illustrative example rather than a description of a particular real record.

During gathering, a record is stored as a row within a snapshot and contains information including a case identifier (`case_id`), offence type (`category`), details (`description`), place (`block`) and date (`record_date`). The `area` field indicates which organisation reported the record. The Anaheim normaliser only processes records where `source_id` is equal to `anaheim-incidents` and `area` is `Anaheim Police`.

During normalisation, the source name is set to `anaheimcrime_anaheim_incidents` and `case_id` is copied to a new field called `source_record_id` as text. There is also a `source_record_id` field in the raw exported data, but this is not used to identify cases. The offence type is mapped to a recognised category and the original offence type is retained in `source_code`. The `record_kind` is set to `crime_incident`, the date is checked to ensure it conforms to year-month-day format, and time and geographical information remain null when they are missing.

For this illustrative record, if the location includes `BLOCK`, the normalised record will also have `location_precision` set to `block` and a `location_not_exact` flag. Further, `missing_coordinates`, `missing_time` and `timezone_unverified` flags will be set when applicable. These indicate that coordinates and a time of day are absent and that the timezone has not been validated. The block precision indicates that the reported location identifies a street block rather than an exact incident position. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

Coordinate enrichment is a separate stage after normalisation. A combined construction process utilises previously stored geocoding information matched to the city context and original location to determine whether to assign coordinates to a record. If so, the record is assigned both latitude and longitude and a location precision, which may be either `block` or `approximate`. Records do not automatically have exact location precision just because they contain coordinates. The `missing_coordinates` flag is cleared and `location_not_exact` remains. Separate from the incident fields, the geocoding provider, method and related information are stored. For records for which no suitable geocoding information was found, coordinates remain null. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

At the storage stage, the loader searches for a row with matching source and source record identifier. Where there is no match, it adds a new entry together with a row per quality indicator. Should the normalised and enriched information be reloaded, an exact match is identified and this record is recognised as unaltered. However, where a further load contains the same identifier but a different offence type or other altered information, the previously stored record is retained and the incoming record is reported as held for further examination.

At the retrieval stage, a search using both source and source record identifier provides the stored information and sorted quality indicators. These can then be compared with the information provided to the loader to confirm that all information, including null values, has successfully passed through the system. As mentioned above, geocoding provenance is also stored, but it is separate from the 17 fields used to represent records and is not included in the standard incident retrieval result. [[task:#35]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/35) [[task:#36]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/36)

Two aspects of the information are preserved. Source details are retained alongside the recognised category, allowing a user to see what information was provided by each source. Where information is absent, this is indicated by nulls, while location precision and separate geocoding provenance describe how coordinates were obtained. A later component can then assess whether information should be used for specific purposes.

#### Design alternatives for the data foundation

Several choices in Goal 1 were not forced, and the alternatives clarify why the current design was chosen. Key architectural decisions relating to the data store, server, mapping and client components are described in more detail within the Design Decisions section.

*Exchange format.* For the standalone command-line workflow, the normaliser and loader exchange information using a standardised JSON list. Data can also be transferred directly between functions, as it is in the combined builder, without creating an intermediate file. However, that approach does not produce a middle file to examine between data normalisation and loading. CSV files are easily viewed within spreadsheets but require some method to recognise where a null value occurs and differentiate it from a blank string. JSON explicitly represents nulls and can also represent the list of quality flags used within this project. The data transfer specification details the information which both the data normaliser and loader use. [[task:#10]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/10) [[task:#11]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/11)

*Flags as rows or as a column.* As mentioned above, quality flags could be held in another column of the incidents table, allowing both incident information and relevant flags to be contained in a single row. However, multiple flags may apply to one incident and queries involving flags would need further processing to identify relevant data. An alternative is to maintain a second, related data table containing one row for each flag. This allows incidents associated with a specific flag to be queried directly. Furthermore, the database can ensure that no more than one instance of any given flag is associated with each incident. As noted earlier, an extra query or join is needed to obtain full incident details. [[task:#32]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/32)

*Duplicate handling.* One alternative would be to overwrite existing data when newly loaded information differs, allowing a later version to replace the previously stored record. However, our approach retains the initially accepted record and reports the conflicting incoming record as held for further evaluation. It does not store both versions in the incidents table. This avoids allowing unchecked changes to information that has already been accepted. To automatically overwrite data, rules regarding how to update source data and maintain a version history would be required, which remain to be decided. [[task:#35]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/35)

*One mapping per source.* Whilst a single mapping could be used for all sources to minimise code duplication, the three sources have further differences. As mentioned above, both Costa Mesa and Fullerton provide service calls and the Anaheim source provides incident information. Sources also differ in terms of the types of information they provide, including date and time formats and geographical information. Individual mappings emphasise these differences. Helper functions already support validation within the normalisation code; however, further sharing of validation across sources may also prove useful. [[task:#11]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/11) [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

*Saved snapshots or live requests.* As discussed in the proposed approaches, one benefit of saving snapshots is that imports can be repeated using previously saved data. The Anaheim and Fullerton snapshot metadata also retain original file names and hash values, which can help identify where differences originated. However, the 17-field standard does not include a field to hold original file names. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

#### Risks and mitigations

Two key areas where issues may arise relate to record types and locations. Firstly, users may assume that a service request relates to a confirmed crime. To avoid this, we store both the record type and original source information and describe which record types are included within each data set. Secondly, users may assume that approximate geographical information identifies specific crime addresses. Data entries include a `location_precision` field, and a map marker represents the assigned location at that level of precision rather than necessarily showing where an incident took place. [[task:#95]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/95) [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

A third risk is that the Anaheim records, obtained through an independent site, differ from the city's own records. To avoid implying that our stored data is separately validated city data, we provide information about where the data comes from. Comparing our archived data with relevant city data remains an additional check to undertake. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

A fourth risk concerns source reuse conditions and attribution. No specific reuse licence has been confirmed for the additional sources. Before further redistribution or expanded use, we will check these reuse terms. As mentioned earlier, executing the prototype does not establish permission to gather, store and redistribute data from external sources. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

A fifth risk is that a source changes its format. Saved snapshots preserve the input used for the current implementation, and fixture tests check that the existing mappings continue to process that input correctly. However, these tests do not detect format changes on external sites. To recognise and confirm suitable data for inclusion, a later process would need to analyse and confirm the format of newly gathered data. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

A final risk is schema growth. Introducing new information into the common data format may influence a number of areas, including data normalisers, importers and query facilities. To address this, we will amend both the data format definition and relevant system elements and then recheck existing and example data, including data incorporating the new information, to confirm continued correct functioning. This is a process to be undertaken as work progresses; we do not suggest that a system for automatically updating data schemas is in place. [[task:#10]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/10) [[task:#32]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/32)

#### Ethical and legal considerations

Crime-related data concerns actual events and places. Both Costa Mesa and Fullerton data were obtained from local city websites. For Anaheim, data was obtained from another website which references a city website as its source. This latter data has not been cross-checked with the relevant city website. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

No dedicated fields are provided within the standardised data to store personal names. However, descriptions and reported locations may still include identifying information and should be checked. As mentioned, the project retains original location information and identifies assigned coordinates according to their precision. A block-level location should not be interpreted as identifying someone's home or an exact incident position. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

The project avoids exaggerating information. Published records reflect information that was received, documented and made available; they should not be assumed to include every event. Different organisations also document and categorise events in different ways. Thus, a greater number of records from one city does not indicate that this city is less safe. Information is provided to show what the samples include and which incident periods they cover. Risk to individuals and relative levels of crime between cities are not determined from these samples. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

Lastly, members of the group check information sources. Simply using a source to develop a class example does not establish whether information from that source can be reused. Appropriate procedures relating to reuse and acknowledgement of sources need to be confirmed before further use or redistribution. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

#### Adding a new source

When adding new cities, a new source should be analysed to determine its provider, how to access it, which areas it covers and any relevant conditions. A snapshot of inputs should then be taken and example test data, including blank, unusual and repeated entries, produced.

A source-to-standard mapping is then established. For each piece of information, the team decides whether the source provides useful information directly, information needing transformation or no information. Additionally, the type of record and level of geographical detail are identified. A call for service should not be recognised as a confirmed offence without evidence to support this.

Before importing information from a source into a database, the mapping should be validated using test data. When geographical information needs to be obtained, further validation of how, at what level of detail and from where this information is obtained should be undertaken. The team should then import the test data into a new database and compare both the number of items and the information held with the expected normalised records. Reimporting the same data should confirm that the stored records remain unaffected.

Finally, the team should amend both the source documentation and the proposal to highlight any constraints relating to the newly added source. As mentioned above, the existing normalisers, loader, combined builder and tests provide examples of how to perform these tasks for the three existing data sources. However, adding further data sources will still require specific work; supporting the three existing sources does not automatically result in further sources being supported. [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

#### Acceptance summary for Goal 1

Table 4 collects the Goal 1 objectives, supporting evidence and current limitations. The checks distinguish implementation for the saved samples from unresolved source-adoption and coverage questions.

*Table 4 — Goal 1 objectives, evidence, and status.*

| Objective | Evidence | Status |
|---|---|---|
| 1.1 Collect public records with type, location, date, and time | Three saved samples containing 19 Costa Mesa records, 96 Fullerton records, and 255 Anaheim records; source evaluation and import documentation | Samples collected for three sources. Anaheim supplies no time of day, and some categories remain unclassified. Source adoption, reuse terms, and refresh frequency remain open. |
| 1.2 Organize records into a consistent format | Documented 17-field representation; Costa Mesa normaliser; Anaheim and Fullerton mapping functions; source-specific tests | Implemented for the three saved samples. The nine city-normalisation tests passed in an assistant-run check. All three samples retain null timezones because source timezones remain unverified. |
| 1.3 Store records and verify counts and retrieved values | SQLite schema, loader, retrieval verification, combined builder, and repeat-load checks | An assistant-run fresh build stored 370 records, including 353 with coordinates. Reloading the enriched stored records reported 0 inserted, 370 unchanged, and 0 held; retrieval verification reported no differences. |

The combined check extends the earlier Costa Mesa-only verification. It confirms that the saved three-city inputs can be normalised, enriched from saved results, stored and retrieved consistently in the checked version of the prototype. It does not establish that the samples are complete, that source timezones are verified or that approximate coordinates identify exact incident positions. [[task:#35]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/35) [[task:#36]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/36) [[task:#97]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/97)

### Goal 2 requirements and planned activities

When a user selects an area on the map they should be able to answer two questions: how many records are in that area and how are they distributed by reported type, date and hour? The analysis counts source records not map markers. A single map marker may represent multiple calls from the same block so counting map markers would mean that 5 calls could appear to be the same as 1. That's why the [Goal 2 spec](../docs/specs/crime-pattern-analysis.md) requires the map, the totals and the charts to be based on the same set of selected records. The analysis and verification of this was documented in the Preview under [[task:#101]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/101) and the final expansion is tracked under [[task:#118]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/118).

Obj 2.1 and Obj 2.2 use the same selection at different stages. Obj 2.1 is the one which decides which records are in the selected area and calculates their frequencies. Obj 2.2 is the one which presents the results so that a reader can compare the categories and look at the records behind the count. So for instance a reader could center the map on a library, select a 1 mile radius and restrict the search to the reported burglary category. A useful result would be to allow that reader to click on a marker and see the records which make up the count. The selection is defined by the stored coordinates, the active filters and the saved dataset. How you interpret it is down to the source classification and coverage as described in §1.

In the Flask prototype panning puts the center you want under the middle of the map. You then submit the area form which records both the center and the radius in miles. The circle appears to show the area that has been selected so subsequent panning will keep that selection attached to the original center until you submit the form again. If you change the city or the reported type it will re-use the center and radius that were previously applied. That distinction allows the user to go and look at another part of the map without inadvertently changing the records that are being counted in the current summary.

#### Counting records by type and time

When you apply an area the page sends the center and radius to the [map endpoint](../prototype/app.py) along with any active city or reported type filters. Flask reads the saved SQLite data, pulls out the records within that radius and applies the filters. The frequency module then takes that selection and processes it. The response it returns is the records, the total and the counts by reported type. The page uses that one response to build both the marker popups and the summary, whilst maintaining the circle that's displayed in line with the active selection.

This gives the reviewer a very direct route into a dispute. First confirm the center, radius and filter values. Then go on to compare the source IDS in the response with the source IDS in the popups. Then compare the resulting record count and category groups with the summary. A difference in the response can be attributed to selection or grouping. A response that matches the fixture but there's a mismatch on screen points the review in the direction of rendering. The same applies if multiple rows share a coordinate.

The standard browsing view has a very different function. With no area active it just shows the filtered set of mapped records and the source coverage text will be the city snapshots. Once an area has been applied then the selected area message and chart will be the ones that are relevant to the query. An area can be empty and yet have a city wide coverage count > 0. The city wide figure will be the figure for data availability and the empty area will be the figure for the current selection. The standalone HTML snapshot is for browsing the records embedded in it. You need the Flask app to reproduce the area query and chart (as per the [prototype instructions](../prototype/README.md)).

The [area filter](../prototype/area_filter.py) does the search as a circle around the center you submit. It uses great circle distance so the distance is in miles regardless of the fact that the inputs are lat/long. The inclusion rule is distance less than or equal to the radius you choose. A record on the boundary therefore is included. A zero mile radius is a valid radius and is a useful test case as it will include records at the exact center point even if multiple records are at that point. Invalid center or radius values will be rejected by the input validation. A successful query with no matches will return a zero to the user for that particular query.

Source locations constrain what a radius result can actually establish. An interpolated point within a block gives the prototype a fixed position to test against the circle. If that point is near the search radius boundary, part of the same block may lie on the other side of the circle. The search makes a consistent decision based on the stored position and the popup will retain the precision label. A record which has no usable position will remain in the stored sample but won't be able to contribute to any radius result. [Multi-city map notes](../docs/multi-city-map.md) detail how approximate locations are derived and stored for reference.

The data saved gives us three different denominators. There are 370 stored records, including 353 with plotted positions. Grouping those 353 records by city and coordinates gives 310 mapped locations. For Fullerton, 88 of the 96 stored calls are plotted. A circle large enough to contain all 88 of the plotted calls provides no location data for the remaining 8 calls. For a filtered area the total selected can be even smaller. That total must be derived from the response to that query.

This also explains why a map and a chart can show different quantities yet still agree. Take the case of a popup with two reported calls at a single mapped point. That point will give rise to one marker and two records. If the calls are of different categories then each category will have one record. If the calls are of the same category then that category will have two records. Counting markers would undercount the actual number of records and could therefore lead to a different relative height of the bars in a different visualization. Comparing source ID and source together maintains identity when different datasets use the same identifiers.

#### Interpreting counts by reported category, date and hour

The [frequency module](../prototype/crime_frequency.py) will count each selected source record once in the overall total. It will group the available types and will read the standardized date and time fields independently. This is important where data is incomplete. A usable date will contribute to the daily total even if the source has no time. A usable time will contribute to an hourly bucket where there is no date. An hourly bucket such as 09:00 will cover the clock times from 09:00 through the end of that hour and will combine those records across dates. The module will read the supplied clock time as such, without converting it to a common timezone.

In the full saved map snapshot we have dates for 353 of the 353 mapped records. Usable times are available for 107 of those (around 30%). So the daily breakdown will cover all of the mapped records in that snapshot, the hourly breakdown will cover the 107 records with known times. For a particular radius query those denominators would have to be recalculated for the selected rows. The prototype has no mechanism for assigning the missing hours to midnight or for spreading them across the day. We simply leave those records in the total and exclude them from the hour groups as the source data had it.

Category comparisons need the same care. A call for service in the burglary category could be for an alarm or could be a request for dispatch. An incident record comes from a different reporting process. The prototype will preserve the source and record type for the user to inspect. A chart will then compare the selected rows on the available categories. It can't tell you the actual number of confirmed crimes or compare the safety of one city to another as the coverage periods, the definition of the event and the availability of data in different areas is all different. A low figure will reflect both the number of records in the snapshot and the area and the filters that the reader has chosen.

The browser summary as it stands shows the total and the counts broken down by reported type. The analysis module already does the date and hour grouping for the other callers and the browser response for the area summary is currently returning the category counts. Displaying the date and hour groups in the browser is an integration. That could be the subject of a future review where we'd compare the groups with the independent counts over the same selected IDs and verify that the view is showing how many records went into each of the time breaks. The team still need to work out how to deal with timezones across the sources and whether or not a particular analysis should exclude the canceled calls.

#### Reading the category chart

The chart has a horizontal bar next to each exact category count. A full bar indicates that all the records in the active selection fall into that category. The bar is sized to represent the category count as a proportion of the selection total. So a single theft in a 3 record selection would be one third of the way across the bar. A city or type filter can alter the denominator. If the filter is such that it leaves just that one theft record, the bar will be full and the count will still be one. When comparing two different searches it's important to look at both the count and the selection total as two bars of equal length can represent very different numbers of records.

The unclassified figure is derived by taking the total and subtracting the sum of the classified figures. The row is shown when the result is positive which enables reconciliation of the rows to the total even where some of the records don't have a category. The inclusion of the numerical column alongside the bars enables the reader to check the result without having to judge the length by eye. The proportional bar tells you how the selected records are distributed and the number tells you how many records contributed to that category. Both values are available in the same view.

The chart is driven by the active selection. Altering the radius and reapplying it will trigger a new query. Changing the city or category will re-draw the chart for that area. If a prior request is still in progress then that will be canceled as a new selection is made. This ensures that a chart from an earlier query doesn't reappear for a different set of filters. An empty result will clear the rows and display the no match message. Clearing the area will hide the chart and the map will return to its current browsing filters. If the request fails then the application will show that the area results are unavailable and the previous chart will remain hidden. These states allow the reader to tell the difference between a valid zero and an unavailable result.

#### Verifying Objectives 2.1 and 2.2

Goal 2 is verified in two ways. Firstly a controlled fixture gives us known results which we can check row by row. Secondly a run against saved data shows how the operation deals with the actual data shapes of the prototype (including missing fields). The table below summarizes what each layer verifies and where the reviewer is pointed to in order to investigate a failure.

| Objective and layer | Check | Expected evidence |
|---|---|---|
| 2.1, distance calculation | Use records inside, on and outside a known boundary | Records inside and on the boundary are included. Records outside the boundary and those without usable coordinates are excluded. |
| 2.1 Frequency computation | Pass the standardized SQLite records through the area selection and frequency analysis | The expected source IDs, totals, categories, dates and hours all match the fixture values. The absence of a component will only impact its own group. |
| 2.2 Flask response | Compare the selected identities against the returned total and category groups | The total will be equal to the number of rows selected. The city and type filters will be applied within the chosen radius. |
| 2.2 browser summary | Apply an area, widen it, change the type filter and clear it | The counts and bar values will update in line with the current selection. An empty or cleared selection will leave no visible stale chart. |

[Flask fixture](../prototype/test_app.py) shows the comparison end to end. At radius zero the center has one burglary and one unclassified, making a total of two. The chart shows both categories with a count of one and a bar scale of two. If you increase the radius to two miles you get one additional theft record, bringing the total and the bar scale to three. If you filter to just theft you have one record and a bar scale of one. An empty selection will hide the chart. The regression test also verifies that the chart updates appropriately when a filter is applied and that it disappears when the area is cleared. All of the expected behaviors are captured in explicit assertions.

The browser regression exercises the real page events in headless Chrome or Chromium. It uses the SQLite fixture responses and an offline version of Leaflet's drawing layer as the offline substitute. That allows us to validate that the form and filter updates the chart counts as expected, without having to bring in tile availability. During a live review you could of course just open up the Flask map, make a known selection, look at the circle that's visible and then compare the popup source IDs with the total and chart that's displayed. The [statistics and visualization guide](../docs/crime-statistics-visualization.md) has the setup and the focused test command and [PR #109](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/pull/109) has the chart implementation and the verification.

#### Comparing ways to select and summarize an area

The prototype uses a circle as the input as that can be described by a center and one distance. That makes it trivial to reproduce a saved query and gives the reviewer a well defined boundary to test against. A neighborhood polygon would answer a very different question (membership in an administrative or user drawn area) and would require a polygon source or drawing control, a rule for the boundary points and tests against the selected geometry. A map viewport would give an immediate view of the records that are currently visible but that view would change as you zoom and as you change screen size. Those alternatives could be considered if a future user story required them. The current proposal is to use the circular selection which is already supported by the prototype and is linked to Objective 2.1.

An area query could also be done in a number of places. The standard browsing view already has the mapped records in place for the city and category controls. You could do the radius calculation there and get fairly rapid feedback on that particular copy of the data, though the client would then be responsible for re-implementing the server's membership and frequency rules. The current Flask path makes use of the existing Python modules and provides the result for both the popups and the summary. A database side spatial query would be worth looking at if the dataset in question later on becomes too large to be read and filtered in this manner. Any such comparison would have to be done on the same input rows and would have to account for any differences in units, boundary behavior and the treatment of null coordinates. A faster implementation would still be required to return the same expected IDs as per the existing fixture.

The chart also involves a decision as to what you want to encode. You could encode the exact counts which would obviously allow you to verify directly against the underlying rows. You could encode the shares of the current selection which would tell you whether one category was a large or small proportion of that selection. A chart based solely on the largest category would always have a full length bar regardless of how much of the results were actually in the other categories. A scale based on the total of the selection gives the bars a common interpretation within that selection. Across searches you need the total to interpret a change in the length of the bar. The accompanying count is what enables those comparisons.

| Approach | Question it answers | Evidence needed to verify it |
|---|---|---|
| Radius around the applied center, implemented | Which mapped records are within this radius of this position? | Stored coordinates, units selected and a test at the exact boundary. |
| Viewport based selection (potentially extendable) | Which mapped records are visible at this zoom level and screen size? | Captured map bounds and tests for viewport changes. |
| Polygon selection, possible extension | Which positions lie within a specified neighborhood or user drawn area? | Polygon geometry, coordinate system, an explicit boundary rule and known test points. |

#### Demonstrating a reproducible search

A demo reviewer can build the database from the saved snapshots and then fire up Flask according to the instructions in the repo. In the browse view, verify that the three sources are there and that the coverage figures are as expected (i.e. they show the number of mapped and unmapped records). Pick a location near a visible marker and note the source ID that's available in the popup. Apply a one mile selection around the map center, keep the same filters and record the selected total as shown under the area controls. Open up the retained marker if it's still valid and identify the records in its popup. A single dot can in fact be responsible for more than one row in the total.

Next change one control at a time. With a smaller radius and the same center the set of returned record IDS must be a subset of the larger radius set. With a new type filter and the same circle the records that remain must all be of the required type and the total must reflect that narrower set. If the area is cleared the marker layer should revert to the browsing selection for the current city and type. The comparisons are a useful manual check even if you're starting from a different position. The exact numbers for the controlled fixture are given above as the stored test positions give you an independent expected answer.

| Demo action | What to record | What to compare |
|---|---|---|
| Apply an area | Center, radius, active filters and selected total | Popup the record IDs and the sum of the category rows (including Unclassified). |
| Reduce the radius at the same center | The two radii and both totals | Whether the smaller selection is made up entirely of records from the larger one. |
| Change the reported type | The applied type and the chart count | Whether each retained popup record matches the type and the bar scale uses the new total |
| Apply an empty area | Empty result message and chart visibility | Do the previous markers and chart values go away? |
| Clear the area | Current city/type and restored markers | Whether the page continues to browse with the selected filters. |

In the live demo, we selected Anaheim and left the crime type filter on “All crime types.” A 1-mile search around the map center returned 21 records. Keeping the center and filters unchanged, we expanded the radius to **2 miles**. The search then returned **78 records across 64 mapped locations**, and the category chart updated to reflect the larger area. Because the record total exceeds the number of mapped locations, some locations contained multiple records.

Record membership can also be checked without actually counting the popups. For a known center you can independently work out which fixture coordinates lie within the radius and hence which source IDS you'd expect to be present. Get the area result via Flask and do the ID comparison first. Then group the expected rows by reported type and check the count and proportion of each group. A matching total on its own could be misleading if one of the expected records had in fact been dropped and one of the out of area records had been included in its place. The same identity first comparison is useful in checking the results when different types share a coordinate or when similarly named records come from different sources.

An older synthetic example from the [frequency tests](../prototype/test_crime_frequency.py) provides a separate check on temporal grouping. In a 2 mile selection centered at 33.84, −117.91 we expect a total of three across the two coordinate pairs. The type groups are two thefts and one assault. The dates give us two records on the 19th October and one on the 20th October. Combining the matching clock hours across the two dates gives us two records at 09:00 and one at 21:00. This example provides an independent check on the calculation (separate from the charting) and gives a reviewer counts which are small enough to reproduce by hand.

#### Checking coverage when presenting results

The difference between the import and the mapped sample is apparent in the table below. The figures are from the snapshot of the map as documented in the [multi-city map notes](../docs/multi-city-map.md). The difference between the stored count and the mapped count is the number of records that can't be used in any radius comparison. The table makes that difference in source very clear so a reader can explain why the full map and the database don't add up to the same total.

| Source city | Stored records | Plotted records | Records without plotted positions |
|---|---:|---:|---:|
| Costa Mesa | 19 | 19 | 0 |
| Fullerton | 96 | 88 | 8 |
| Anaheim | 255 | 246 | 9 |
| Combined snapshot | 370 | 353 | 17 |

A map screenshot or chart in a review must identify the city, type and radius that were used and clearly separate the overall snapshot from the selection that is shown. If you're looking at a Fullerton chart for instance you should be able to tell from it whether it's the full set of Fullerton calls or just the calls within a particular circle. If the selection is made on approximate points then the marker details will give you some context as to any calls that are near the edge of the circle. The reviewer can re-run the query with the same center and the same dataset and check the counts without necessarily needing to know the exact addresses behind the approximate points.

A follow-up test on timestamp display can use a fixture with one record that has both a date and an hour and another that has the same date but no hour. The expected daily total for that date is 2. The expected hourly contribution is 1 (one record selected with a usable hour). Auditing those three figures against the same selected IDs would show that the date and hour panels account for their coverage and still reconcile to the overall category total.

For the final review the affected pipeline sections can be looked at in isolation if there's a disagreement. For instance a date group may match the stored dates even if the number of usable hours is less than anticipated. The reviewer should look at the rows with the missing hours and verify that the source actually doesn't have those timestamps. If a chart value changes without a corresponding set of marker records then you need to capture the request parameters and selected IDs prior to making any of the control changes. Those inputs will make the case reproducible and will allow you to determine whether the discrepancy first shows up in the data, the query or the display.

A further check for the next iteration is to pair filter combinations with deliberate missing values. In a fixture with a dated record lacking a time, a date filter can include that record if the date qualifies. A filter requiring an hour needs a documented rule for records with no usable hour. The same rule must govern the map and chart and be visible in the test's expected IDs. Validating one city with known hours and another with mostly unknown hours helps illustrate why a single chart coverage percentage does not describe every search. Comparing those results with the saved-data coverage report keeps the documentation tied to the actual inputs.

The current implementation has been checked with bounded class snapshots and purpose-built fixtures. To set a response-time requirement in CPSC 491, the team can agree on a representative stored dataset, a standard query, and the machine and browser configuration used for measurement. Timing should distinguish the first load from an area update and should include a query that yields many markers. The current tests establish correctness for their fixtures. The proposed timing exercise would supply evidence for a performance requirement once the team agrees on a target.

For the next integration review, the team can use the same procedure after adding combined date or time controls. Test one selection with complete timestamps and another with a mix of known and missing times. For each, record the applied filters, expected IDs, overall count and eligible timestamp count. Compare map popups and summaries against those IDs and repeat after clearing the filters. A documented fixture and a saved-data walkthrough give later reviewers separate evidence of correctness and usability. A response-time target remains an open decision and should be set against a named dataset and environment before reporting performance as an acceptance result.

### Goal 3 requirements and planned activities

Goal 3 covers a desktop browser map with pan and zoom, selectable markers, and combined location, category, date, and time filters. Users must be able to choose a center and radius, see the applied circle, and inspect the available details for a marker. Controls must identify the distance unit clearly. Markers and radius results require usable coordinates. The map must show source-provided details and indicate when values are unavailable. Live tracking, report submission, and emergency alerts are outside the planned scope.

Acceptance under the [Goal 3 specification](../docs/specs/crime-map.md) and [[task:#68]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/68) requires a known dataset that demonstrates pan and zoom, correct marker details, individual filters and their intersection, inclusion of boundary records, exclusion of invalid locations, and the no-results state shown in Figure 5. Repeat searches must update the boundary and marker set together. If a search fails, the application must display an error message without showing previous markers or statistics as results of the new search.

The initial Flask and Leaflet demo serves the map and retrieves SQLite records. The map setup and data connection are tracked in [[task:#23]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/23), [[task:#24]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/24). The demo groups records at shared coordinates into selectable markers. The broader marker work is tracked in [[task:#27]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/27). Filter controls and result updates are tracked in [[task:#29]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/29), [[task:#30]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/30), [[task:#31]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/31), and center selection and boundary display under [[task:#33]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/33), [[task:#34]](https://github.com/miketruong91/CPSC490-G08-Crime-Busters/issues/34). Basemap terms for broader use, offline behavior, the search API contract, displayed radius units and bounds, and the desktop performance target still need agreement.
#### Interactive map

Users will use an interactive map to explore crime information for a defined area. They will be able to see where crimes have occurred and analyse crime spatially – without having to look at underlying data.

Users will be able to both zoom in and out and switch between areas. Crime information will be indicated by map markers. Where two or more records refer to the same location, these will be consolidated into one marker to avoid multiple markers being shown and to enhance clarity.

Clicking on a marker will show relevant crime information (including type, date and time). Users will be able to view this information without leaving the map. Where information is not available for any record, this will be recognised and not replaced by estimated information.

**Easy to use.**

Controls will be provided to enable users to alter their search definition (without re-starting the system). As mentioned earlier, the map will be used to explore past crime information – it will not be used to monitor or predict crime.

**Map.**

An interactive map will be created using the Leaflet JavaScript library which enables map markers, switching between areas and pop-up boxes as well as defining circular areas. Leaflet provides the required facilities to implement the requirements set out for Goal 3.

Flask will facilitate interaction between the system and an SQLite database. Users’ search definitions will be checked by the system which will then retrieve relevant crime records and send them back to browsers. Map markers will then be updated to reflect these records.

Splitting system and database functions in this way facilitates system maintenance and allows individual sections to be altered without impacting significantly on other sections.

Any records with non-valid or absent geographical information will not be used to create map markers. However, such records may still be stored in the database (if they contain useful information for other aspects of this project).

**Building on the prototype.**

Rather than creating a new system for displaying crime information, the system will extend the existing prototype. As more data becomes available, further approaches for managing map markers and enhancing database queries will be assessed to ensure that the system continues to work effectively.

#### Searching

Users will be able to search for crime information by location, type and by date and time. Appropriate information will then be shown for further analysis.

**Location.**

Users can specify particular locations for which they wish to explore crime information. Relevant crime information will then be retrieved by the system and shown as map markers.

**Crime types.**

Users can also specify particular crime types for which they wish to explore information. Available crime types will depend on those defined in the chosen data set. If no crime type is specified then all crime types will continue to be considered.

**Dates.**

Users can search for crime information within a specified period. The system will check that both start and end dates are valid and will not assume that records with no date information match any specified date period.

**Times.**

Users can also search for crime information during specified times. Particular attention will be given to times that straddle midnight – for example, to include both parts of a period spanning from 10pm to 2am where applicable.

As mentioned above, users will also be able to use more than one search criterion. All applicable search criteria must be met by records shown. If a search criterion is removed then the system will update the information shown to reflect any remaining search criteria.

#### Geographic analysis

**Custom radius.**

Users will also be able to define a circular area around a nominated location – providing another method of searching for crime information, beyond just searching within defined city and district areas.

A centre (defined by latitude and longitude co-ordinates) and radius (defining the furthest distance from the centre at which crime records will be considered) will be specified by users.

For example, users may wish to search for crime information within two miles of a particular area. The system will calculate the distance between the nominated centre and each suitable crime location.

One approach for calculating distances is to use the Haversine formula which takes into account the Earth’s spherical nature to estimate distances between two points.

The formula is as follows:

a = sin²(Δφ/2) + cos φ1 × cos φ2 × sin²(Δλ/2)

c = 2 × atan2(√a, √(1 – a))

d = R × c

Where φ is latitude, λ is longitude and R is the radius of the Earth. Distance is given by d.

Suitable records are those for which the distance calculated is less than or equal to the nominated radius. Records outside this area will not be shown.

A circular area will be shown on the map (again using Leaflet) to indicate the area for which users are searching. Both the circular area and map markers will be updated when users alter either the centre or radius of their search.

As mentioned, the radius search will also be used in conjunction with crime type, date and time search criteria to further refine geographical searches.

**Validation.**

Appropriate checks will be made to ensure that users’ searches are dealt with correctly. Latitudes must be in the range -90 to +90 degrees and longitudes in the range -180 to +180 degrees.

Search radii must be numerical, finite, and nonnegative. A zero-mile radius is also valid and will include records at the selected center.

If inappropriate information is entered by users, relevant messages will be shown to help them recognise and amend their entry.

Distinctions will also be made between failed searches and searches which return no matching records. Where no records meet users’ search criteria, an appropriate message will be shown and previously displayed map markers will be cleared.

If a search fails due to a system or network error, the previous markers and statistics will remain cleared. An error message will inform users that the results are unavailable and allow them to retry the search.

As noted above, absence of matching records does not indicate that there is no crime for a particular geographical area. Rather, results will depend on the extent to which data is both complete and accurate and covers relevant areas.

#### System development and testing

System development will occur in stages to minimise complexity. Initially, map markers will be tested and connections made between SQLite, Flask and Leaflet.

Subsequently, separate search criteria will be added and tested. Multiple search criteria will then be combined and tested.

Following this, custom radius searches will be implemented and tested using records with known geographical details. Records inside, outside and on the edge of a specified search area will be confirmed as being correctly treated.

Finally, system, usability, performance and validation aspects will be addressed.

Goal 3 will be tested using the following checks:

| Test case                           | Expected outcome                          |
| ----------------------------------- | ----------------------------------------- |
| Interactive map                     | Suitable markers shown                    |
| Map marker clicked                  | Relevant record information shown         |
| Multiple records with same location | Records grouped into one marker           |
| Crime type specified                | Only matching records shown               |
| Date(s) and/or time(s) specified    | Records correspond to specified period    |
| Multiple search criteria used       | Records conform to all specified criteria |
| Radius specified                    | Suitable records within area shown        |
| Record on edge of search area       | Record included                           |
| Zero-mile radius                    | Records at the selected center included   |
| Invalid search information          | Appropriate error message shown           |
| No matching records for search      | Appropriate no-results message shown      |

#### Integration and further work

As mentioned, the interactive map will complement the analysis facilities developed for Goal 2 so that both show the same set of crime records in response to users’ searches.

As noted, there may be fewer map markers than crime records – since more than one record can refer to the same geographical location. This should be recognised when integrating the system components.

The existing prototype uses Flask and Leaflet to provide a first version of the system. It was reported that 19 test records were shown using 13 map locations and that 51 tests were successful.

Further work includes adding further search options, confirming how the custom radius search works, enhancing validation checks and ensuring that both the interactive map and analysis facilities show consistent information.

Overall, successfully completing Goal 3 will provide users with an effective interactive facility to explore crime information for specific geographical areas and assist in supporting the facilities provided for Goals 1 and 2.

#### Advanced filtering and user interaction

An interactive map will allow users to further tailor the information relating to crime which they view. Rather than showing all crime information, users will be able to define which information is shown – making it simpler to analyse crime in specified areas.

**Customizing information.**

Users will be able to specify which types of crime (and times) they wish to view. For example, a user wishing to investigate car theft can define this type of crime and avoid having to scan through other crime information to find relevant information. Unwanted information will therefore not be shown.

**Multiple criteria.**

Users may wish to define both a type of crime and a geographical area and time period to investigate. Using these criteria, suitable crime information will be shown.

**Updating and resetting.**

When users define criteria to refine information, the map will update – without users having to re-open or re-load the map. Users can also reset their criteria and re-display the initial map information.

**Consistency.**
Only crime information matching user-defined criteria will be shown. Crime information which does not meet the defined criteria will not be shown.

**No matching information.**

Where there is no information matching user-defined criteria, suitable information will be shown to inform users that no relevant information was found. Users will then recognise that either no crimes took place in the area of interest or that there is a problem with the service.

#### Performance

Areas with greater populations may have far more crime information than less populated areas.

As noted above, showing many crime locations may affect service performance and complicate users’ ability to recognise separate crime locations.

To avoid showing irrelevant information, the service will use users’ defined areas and criteria to show relevant information. Further, the service may group together a number of crime locations, particularly where they are close together. As users zoom in on such areas separate locations will then be shown.

This will allow users to analyse both broad-scale and specific crime information. For example, users wishing to analyse crime across an area can do so, whilst those wanting to investigate specific crime locations can zoom in to look at particular areas.

As users pan, refine information and click on map locations, the service will continue to operate effectively and will not ‘freeze’.

Services will be tested using both small and large data sets. Small sets will be used to confirm that the service operates as required and larger sets will assist to recognise any performance issues.

Such testing will assist the project team to recognise if further work is required to enhance the service prior to its final implementation.

#### Managing errors

As mentioned earlier, some crime information may be partially or wholly missing and/or contain unsuitable location information.

Rather than disrupting users, the service will avoid placing crime information at an approximate location (for example where location information is unsuitable) as this could lead to users receiving inaccurate information.

For crime information where location details are suitable but other information is missing, relevant information will still be shown. Users will be notified that particular information is not available.

Different types of problems will also be recognised – for instance, where users enter unsuitable location information and where the service is unable to connect to a database.

Suitable information will be provided to advise users of such issues. No specialist knowledge will be necessary to understand this information.

If the service is unable to obtain crime information then users will be advised that this information is currently not available. Users should not assume that no crimes have taken place in an area simply because no information is shown on the map.

Furthermore, the service will avoid presenting old information as if it relates to a newly chosen area. When users alter their search criteria, the map will show information relevant to their revised search.

#### Importance

Users may use this service to obtain useful information regarding crime in their localities. Providing users with inaccurate information may cause them to lose faith in the service.

#### General usability

The service will be designed to enable users of varying skill levels to use it without needing to understand how to reference locations, query databases or recognise different types of crime.

Both map and search/filter functions will be clearly labelled and easily identifiable to facilitate user use. Crime information will also be clearly marked on the map.

Where different coloured markers are used to indicate various types of crime, further indicators or icons may also be introduced so that users do not have to depend solely on colour recognition to recognise different crime types.

Information relating to markers will also be clearly organised and labelled so that users can recognise both the type(s) of crime and time (and any other information) without having to sift through information.

Furthermore, users using the service on hand-held devices will still be able to use and benefit from key aspects of the service.

Testing with users who have not previously engaged with this service will assist to recognise any areas where users may have difficulty using the service. Appropriate changes can then be made to optimise both the location of information and user access to, and control of, the service.

#### Testing the interactive map

As outlined above, testing will be undertaken to establish whether the interactive map meets the required specifications. Both typical and non-typical use cases will be analysed.

Case 1 – More than one crime type

A user searches for an area and selects one type of crime from a list of different types.

Only crime information corresponding to the selected type will be shown. If users then remove their criteria, the originally searched-for information will re-appear.

Case 2 – Multiple crimes at one location

More than one crime record specifies the same location.

All such records will be grouped together and shown as one marker. Users will then be able to access information relating to each of these crime records by clicking on the marker.

This will confirm that information is not lost for crimes occurring at the same location.

Case 3 – No matching information

A user defines both a geographical area and criteria which do not correspond to any crime information.

An appropriate message will be shown to indicate that no matching information was found. The service will continue to operate and users will be able to amend their search criteria.

Case 4 – Partial information

A crime record specifies suitable location information but does not specify a time.

The service will show the available information and notify users that time information is not available. It will not create or estimate a time.

Case 5 – Many crime records

A user searches for an area with many crime records.

Relevant information will be shown and the service will continue to operate effectively. Users will still be able to pan and zoom the map and click on markers.

This case will assist to recognise if further enhancements are needed.

Case 6 – Database unavailable

Whilst trying to access crime information, the service cannot connect to a database (for example due to temporary service issues).

Rather than advising users that no crimes took place, an appropriate message will be shown. Users will then be able to try re-performing a search when the service is working again.

Case 7 – Different areas

A user first searches for one area and then for another.

The map will be updated to show crime information relevant to the second area. Previously found information will not be shown (unless it also meets the criteria for the second search).

Case 8 – User testing

A user (who has not previously used the service) will be asked to search for a geographical area and then to select a crime type and click on a marker.

Users will be able to undertake these actions without needing specific guidance from the project team.

Any problems that users experience will be recognised and taken into account to assist further optimisation of the service.

#### Assessing Goal 3

Whether goal 3 is successfully achieved will be based upon the service’s ability to provide users with accurate and easy-to-use information regarding crime.

Project staff will assess whether users can successfully perform a range of functions including searching for geographical areas, applying criteria and viewing both general and specific crime information.

They will also assess how well the service operates when problems occur such as partial or absent information and/or users entering inappropriate information – and when there are service-related problems.

Test outcomes will assist to recognise which service requirements have been met and which require further development.

By fulfilling these requirements, users will be provided with an effective means of analysing crime information – without needing to analyse extensive information sets themselves.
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

ChatGPT (OpenAI) drafted approximately 100% of the initial wording and verification table for the final Goal 2 expansion in §4. The evidence was checked against the Flask route, the selected-area guide, and the existing fixture assertions. Mike revised the initial draft and added the observed results from the Anaheim radius demo. ChatGPT corrected Markdown formatting and clarified two descriptions about mapped locations and the search boundary. An independent teammate will review the technical claims before merge.

## 8. References

- [1] City of Costa Mesa, “PoliceIncidents (MapServer),” ArcGIS REST Services Directory.
https://apps.costamesaca.gov/gis1/rest/services/PoliceIncidents/MapServer
Accessed: October 20, 2026.

- [2] City of Fullerton, “Fullerton Police Calls for Service.”
https://www2.cityoffullerton.com/webdata/apps/cfs/
Accessed: October 20, 2026.

- [3] Anaheim Crime, “Anaheim crime records,” independent public data site.
https://anaheimcrime.com/
Accessed: November 28, 2026.

- [4] LexisNexis Risk Solutions, “Crime Analytics and Mapping.”
https://risk.lexisnexis.com/law-enforcement-and-public-safety/crime-analytics-and-mapping
Accessed: October 20, 2026.

- [5] Anaheim Police Department, “Community Crime Map.”
https://pd.anaheim.net/280/Community-Crime-Map
Accessed: November 28, 2026.

- [6] U.S. Census Bureau, “Geocoding Services API,” description of address-range matching.
https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
Accessed: November 29, 2026.
