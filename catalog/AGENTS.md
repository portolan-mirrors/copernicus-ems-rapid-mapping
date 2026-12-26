# Copernicus EMS Rapid Mapping products: agent guide

Every claim here is quoted from EMS (the API, its OpenAPI document, the
citation guidelines or the 2020 product manual) or sits beside a query you
can run. Counts are given as queries, because the daily sync changes them.

## What the catalog holds

- The vector layers of the product packages that could be downloaded for
  the public EMS Rapid Mapping activations from EMSR656 on. Earlier
  activations need a login at the EMS API and are not mirrored. Activations
  with no vector package have no subcatalog: see
  [without-vector-products.md](without-vector-products.md). A few delivered
  packages answered an error and are missing; they are listed in
  [`manifest/skipped.json`](https://github.com/portolan-mirrors/copernicus-ems-rapid-mapping/blob/main/manifest/skipped.json) and named in the activation's README. A
  missing activation or product is not proof that EMS made none.
- One subcatalog per activation, at `<category>/[<year>/]<code>/`, for
  example `flood/2024/emsr773/`. Flood, Wildfire and Storm have the year
  level (the year of `activationTime`).
- In each activation, one collection per layer family, `<code>-<family>`,
  each one GeoParquet file and one PMTiles file:

| Family | EMS layers (`source_layer`) | What a row is |
|---|---|---|
| `observed-event` | `observedEventA/L/P`, `previousObservedEventA`, `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`; in 2023 flood delineations also `waterDepthA`, `waterExtentA`, `maximumWaterExtentA` (the 2023 names of the depth and extent layers); `groundMovementA` (line-of-sight displacement of a ground movement product) | The hazard itself: a flooded area, a flood trace, a flood depth class, a burnt area, a fire front, a landslide |
| `built-up` | `builtUpA/P` | A building or building block, with its damage grading |
| `transportation` | `transportationL/P/A` | A road, railway, bridge, airfield, with its damage grading |
| `facilities` | `facilitiesA/L/P` | A civil engineering work (pipeline, dam, power plant), with its damage grading |
| `natural-land-use` | `naturalLandUseA` | A land-use polygon, with its damage or burn severity |
| `crisis-information` | `ancillaryCrisisInfoP/A` | A camp or other crisis element |
| `hydrography` | `hydrographyA/L` | A river, lake or other water body of the reference map |
| `physiography` | `physiographyL` | A contour line (`elev`, metres) |
| `analysis-extent` | `areaOfInterestA`, `imageFootprintA`, `notAnalysedA` | The AOI of the map set, the footprints of the imagery, the areas not analysed (clouds, no data) |

- The [combined collections](combined/AGENTS.md) hold the `observed-event`
  and `built-up` families and the AOIs of every activation in one file each.
  Use them to query across activations.

## Read this first

- **Monitoring products repeat a place.** An AOI can have a first product
  (`monitoring_number` 0) and monitoring products (1, 2, ...) that map the
  same area at later dates. Do not add up areas across them, or across
  product types (FEP, DEL and GRA products of one AOI map the same place).
  `monitoring_number` orders the products of one `product_type` of an AOI
  only: a GRA product with number 0 can be later than the last DEL
  monitoring product (EMSR675 AOI01). Choose a product type, then keep its
  highest `monitoring_number` per `activation` and `aoi_number`; to compare
  across types, compare the imagery dates (`dmg_src_date`, query below).
  Notations such
  as `Previous flooded area` also repeat an earlier extent.
- **Product types.** `product_type` is the API's type: "FEP = First Estimate,
  DEL = Delineation, GRA = Grading, REF = Reference" (OpenAPI document). A
  few activations also have `GRM` products, which the OpenAPI document does
  not list; their packages hold a ground movement layer (`groundMovementA`).
- **Coded values keep their codes, and spellings vary.** `event_type`,
  `obj_type` and `info` hold values such as `5-Flood` or
  `11-Residential Buildings`, as EMS writes them. Some packages deliver the
  bare code (`5`) or another spelling or case of the same class
  (`Flooded Area`, `Flooded area`), and the values are kept as delivered.
  List the distinct values before you filter (query below).
- **The hazard of a row.** `category` is the hazard of the activation, not of
  the row: a Flood activation can map landslides (`6-Mass Movement` rows in
  EMSR680) and a Storm activation floods (`5-Flood` rows in EMSR849). Select
  a hazard on `event_type`, with its spellings (`5-Flood`, `5`), in the
  layers that fill it. `event_type` is null in `floodDepthA`, `waterDepthA`,
  `waterExtentA`, `maximumWaterExtentA` and `groundMovementA`: there
  `source_layer` says what the row is.
- **Observed, modelled and maximum extents.** Flood delineations from EMSR720
  on can have `maximumFloodExtentA` rows (usually notation
  `Maximum flood extent`, in some packages the bare code `507`, and in
  EMSR866 `Flooded area`: `source_layer` is the reliable way to find them),
  and from EMSR843 on `modelledEventA`
  rows with the notation `Flooded area`. Both carry the flood `event_type`
  beside the observed `observedEventA` rows, and are derived, not observed.
  A total of observed area must use `source_layer = 'observedEventA'`.

<!-- claim: the hazard of a row can differ from the category of its activation.
SELECT 'EMSR680 lost its mass movement rows' AS broken
WHERE NOT EXISTS (SELECT 1 FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
                  WHERE activation = 'EMSR680' AND category = 'Flood' AND event_type = '6-Mass Movement')
UNION ALL
SELECT 'EMSR849 lost its flood rows'
WHERE NOT EXISTS (SELECT 1 FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
                  WHERE activation = 'EMSR849' AND category = 'Storm' AND event_type = '5-Flood');
-->

<!-- claim: event_type is null in the depth, water extent and ground movement layers.
SELECT source_layer, count(*) AS rows_with_event_type
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
WHERE source_layer IN ('floodDepthA', 'waterDepthA', 'waterExtentA', 'maximumWaterExtentA', 'groundMovementA')
  AND event_type IS NOT NULL
GROUP BY ALL;
-->

<!-- claim: modelled and maximum extents all carry the flood event_type and start at EMSR843 and EMSR720.
SELECT l.layer, f.first, f.other
FROM (VALUES ('modelledEventA', 843), ('maximumFloodExtentA', 720)) AS l(layer, start)
LEFT JOIN (
  SELECT source_layer, min(CAST(substr(activation, 5) AS INTEGER)) AS first,
         count(*) FILTER (WHERE event_type IS NULL OR event_type NOT IN ('5-Flood', '5')) AS other
  FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
  WHERE source_layer IN ('modelledEventA', 'maximumFloodExtentA')
  GROUP BY ALL) AS f ON f.source_layer = l.layer
WHERE f.first IS DISTINCT FROM l.start OR f.other > 0;
-->
- **Damage is an estimate.** The manual: "damage information provided by the
  Copernicus EMS service should be intended as a proxy and near-real time
  estimation for damage, and not as ground truth data".
- **`area` is in hectares**, "area expressed in hectare" (manual 4.3.1),
  computed by EMS. A few packages store it as text with a decimal comma
  (`3159,401432`); the mirror reads those as the same number.
- **Flood depth.** `value` holds the depth class in metres (`0.50 - 1.00`,
  in some packages `0.50 to 1.00`) in `floodDepthA` and `waterDepthA` rows, which overlap the flood extent
  rows of the same product: filter on `source_layer` before you sum areas.
- **Some rows have no geometry.** A few packages since 2025 hold features
  with a null geometry. They are kept, as delivered, and are not in the
  tiles. Add `WHERE geometry IS NOT NULL` before a
  spatial function.
- **CRS.** Every geometry is EPSG:4326 as EMS delivered it, not repaired.
  The manual says "Spatial data are projected in WGS84/ UTM Zone"; the
  packages in fact hold EPSG:4326.
- **Sources.** `or_src_*` and `dmg_src_*` columns name the imagery or data
  each row was mapped from (joined from the package's source table on
  `or_src_id` and `dmg_src_id`; 997 means not applicable).
- **Countries** in the combined collections are a list: use
  `list_contains(countries, 'Spain')`. It lists the countries of the whole
  activation, not the country of the row: a row of an activation over five
  countries carries all five.
- **Credit every use**: "Copernicus Emergency Management Service (©
  European Union, 2012-present_year)", or per activation "Copernicus
  Emergency Management Service (© activation_year European Union),
  Activation ID" ([citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/)).

## Recipes (DuckDB)

Load the extensions once:

```sql
INSTALL spatial; LOAD spatial; INSTALL httpfs; LOAD httpfs;
SELECT 1;
```

Observed flooded areas in the delineation (`DEL`) products of the
activations that involve one country, in one year (AOIs with only a grading
or first estimate product are not in the result; drop the `product_type`
filter and add it to the SELECT for those), one row per AOI and observation (a first product,
`monitoring_number` 0, or a monitoring product), so that no total adds up
two observations of one place. `countries` belongs to the activation, so an
activation over two countries also gives the AOIs in the other one (check
`aoi_name`). Different AOIs can overlap:

```sql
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

The latest product of each type for each AOI of one activation, with its
imagery date:

```sql
SELECT activation, aoi_number, product_type, product, monitoring_number,
       count(*) AS features,
       max(try_strptime(dmg_src_date, '%d/%m/%Y')) AS imagery
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
WHERE activation = 'EMSR675'
GROUP BY activation, aoi_number, product_type, product, monitoring_number
QUALIFY monitoring_number = max(monitoring_number)
        OVER (PARTITION BY activation, aoi_number, product_type)
ORDER BY aoi_number, product_type;
```

The spellings of a coded column, before you filter on it:

```sql
SELECT event_type, count(*) AS features
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
GROUP BY ALL
ORDER BY features DESC;
```

Activations per category and year:

```sql
SELECT category, activation_year, count(DISTINCT activation) AS activations
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/areas-of-interest/areas-of-interest.parquet')
GROUP BY ALL
ORDER BY category, activation_year;
```

Graded buildings by damage class in one activation, first products only:

```sql
SELECT damage_gra, count(*) AS buildings
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/built-up-damage/built-up-damage.parquet')
WHERE activation = 'EMSR773' AND monitoring_number = 0
GROUP BY ALL
ORDER BY buildings DESC;
```

The AOIs that cover a point (here Valencia), with a bbox filter first:

```sql
SELECT DISTINCT activation, activation_name, aoi_number, aoi_name
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/areas-of-interest/areas-of-interest.parquet')
WHERE bbox.xmin <= -0.38 AND bbox.xmax >= -0.38 AND bbox.ymin <= 39.47 AND bbox.ymax >= 39.47
  AND ST_Contains(geometry, ST_Point(-0.38, 39.47))
ORDER BY activation, aoi_number;
```

The file has one AOI row per product package, so `DISTINCT` lists each AOI
once.

## Find one activation's files

A combined row's `activation` (for example `EMSR773`) names its subcatalog.
The path is in the root catalog's `child` links, then the category and year
catalogs. The per-activation file of a family is
`<category>/[<year>/]<code>/<code>-<family>/<code>-<family>.parquet` with the
code in lower case.
