# Copernicus EMS Rapid Mapping products (Portolan mirror)

A mirror of the vector products of the public
[Copernicus Emergency Management Service (EMS) Rapid Mapping](https://mapping.emergency.copernicus.eu/activations/)
activations, as GeoParquet with PMTiles, styles and agent guides. EMS
produces these maps on request of an authorised user after a disaster: the
extent of the event (flooded areas, burnt areas, landslides, and so on), and
the damage grading of buildings, roads, facilities and land use, mapped from
satellite and aerial imagery.

Start with the [agent guide](AGENTS.md), or open the catalog in the
[data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/catalog.json).

## What is here

| Entry | Notes |
|---|---|
| [Combined collections](combined/README.md) | Every activation in one file per family: observed events, built-up damage, areas of interest. Query across activations here |
| [Flood activations](flood/README.md) | By year of activation |
| [Wildfire activations](wildfire/README.md) | By year of activation |
| [Storm activations](storm/README.md) | By year of activation |
| [Earthquake activations](earthquake/README.md) | |
| [Other categories](catalog.json) | Mass movement, volcanic activity, industrial accidents, other |

Each activation is a subcatalog with one collection per layer family
(observed event, built-up, transportation, facilities, natural land use,
crisis information, analysis extent). A family merges the layers of one
kind over every area of interest (AOI) and every product of the activation.
The meaning of each described column is in the [column reference](columns.md),
quoted from the EMS product manual where the manual defines it and otherwise
written by this mirror (the columns it adds, and a few EMS columns that the
manual does not define); each collection README links it.

## Coverage

The vector packages that could be downloaded for the activations the
public EMS API lists, from EMSR656 (activated 2023-03-24) on. A few
delivered packages answered an error and are missing; each activation's
README names them. The activations with no package
yet (products not produced, or waiting for data) have no subcatalog; they are
listed with their product status in
[without-vector-products.md](without-vector-products.md). The API answers "Authentication credentials were not
provided." for earlier activations, so they are not here. The repository
lists every activation and package the API refused in
[`manifest/skipped.json`](https://github.com/portolan-mirrors/copernicus-ems-rapid-mapping/blob/main/manifest/skipped.json).
Map PDFs, the imagery in the packages and the summary spreadsheets are not
mirrored.

## License

The Copernicus EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/):

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No
> 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the
> information produced by the Copernicus Emergency Management Service shall
> be made available to the public on a full, open and free-of-charge basis.
> However, under exceptional circumstances, dissemination restrictions may be
> imposed for security reasons or for the protection of third party rights.

> Whenever anyone communicates to the public or distributes Copernicus EMS
> information and/or data such as maps or geospatial data they are required
> to inform the recipients about the source of that information and/or data
> by using the following reference

The credit lines, from the same page:

- For the service: "Copernicus Emergency Management Service (© European
  Union, 2012-present_year)".
- For one activation: "Copernicus Emergency Management Service (©
  activation_year European Union), Activation ID", for example
  "Copernicus Emergency Management Service (© 2024 European Union), EMSR780".
- For a specific map and/or geospatial dataset: "Copernicus Emergency
  Management Service (© activation_year European Union), [Activation ID] Name
  of the Area of Interest (AOI): Product Type", for example "Copernicus
  Emergency Management Service (© 2025 European Union), [EMSR780] Kaweni
  (AOI03): Grading Map". The page prints 2025 in this example; EMSR780 was
  activated on 2024-12-13, so by the page's own rule its year is 2024, as in
  the line above.

See [Regulation (EU) No 377/2014](https://eur-lex.europa.eu/eli/reg/2014/377/oj)
and [Delegated Regulation (EU) No 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj).
Many reference features come from OpenStreetMap (`or_src_name` is
`Open Street Map`), which is under the
[ODbL](https://www.openstreetmap.org/copyright).

## Provenance

This is a mirror, not the official publication. The producer is the
European Commission's Copernicus Emergency Management Service, operated by
the Joint Research Centre. The source is the EMS Rapid Mapping API
(`public-activations-info` and `public-activations`, described by its
[OpenAPI document](https://mapping.emergency.copernicus.eu/static/cems_rapidmapping_openapi_specs.yaml))
and the product packages it links. `tools/fetch.py` reads the API at most
one request a second. `tools/stage.py` reads each package, keeps values and
geometry unchanged, except that `area` and `elev` delivered as text are read
as numbers, writes Hilbert-ordered GeoParquet 1.1, and stops when the rows
written differ from the rows of the source layers. Each collection's
`processing_notes` gives the details.
A scheduled job checks the API every day and rebuilds only the activations
that changed; each collection's `updated` field gives the time of its last
build. Column meanings are quoted, where the manual defines them, from the
[Manual for CEMS-Rapid Mapping Products](https://doi.org/10.2760/29876)
(JRC, EUR 30370 EN, 2020).

The build scripts are in
[portolan-mirrors/copernicus-ems-rapid-mapping](https://github.com/portolan-mirrors/copernicus-ems-rapid-mapping).
Report a problem in its [issue tracker](https://github.com/portolan-mirrors/copernicus-ems-rapid-mapping/issues).

## Access

The observed flooded areas in the delineation (`DEL`) products of the
activations that involve one country, in one year (AOIs with only a grading
product are not in the result), one row per AOI and observation (monitoring products map the same
place again, so do not add them up), without a download (DuckDB).
`countries` belongs to the activation, so an activation over two countries
also gives the AOIs in the other one:

```sql
INSTALL spatial; LOAD spatial; INSTALL httpfs; LOAD httpfs;
SELECT activation, activation_name, aoi_number, aoi_name, monitoring_number,
       count(*) AS features, round(sum(area)) AS hectares
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
WHERE source_layer = 'observedEventA'
  AND list_contains(countries, 'Spain')
  AND activation_year = 2024
  AND product_type = 'DEL'
  AND notation = 'Flooded area'
GROUP BY ALL
ORDER BY activation, aoi_number, monitoring_number;
```
