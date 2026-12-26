# Combined collections: agent guide

Every activation of the catalog in one GeoParquet file per family, for
queries across activations. Read the [catalog agent guide](../AGENTS.md)
first: its notes on monitoring products, coded values and damage apply
here too. Every claim here is quoted from EMS or sits beside a query.

| Collection | Rows from | Extra columns |
|---|---|---|
| [observed-events](observed-events/collection.json) | every `observed-event` collection | `category`, `subcategory`, `countries`, `activation_name`, `event_time`, `activation_time`, `activation_year` |
| [built-up-damage](built-up-damage/collection.json) | every `built-up` collection | the same |
| [areas-of-interest](areas-of-interest/collection.json) | the `areaOfInterestA` rows of every `analysis-extent` collection | the same |

The extra columns come from the activation's API record. `countries` is a
list of the countries of the whole activation, not the country of the row.
`activation_year` is the year of `activation_time`; for Flood, Wildfire and
Storm it is also the year directory of the activation (`flood/2024/emsr773/`),
and the other categories have no year directory (`earthquake/emsr782/`).

The rows are the rows of the per-activation files, unchanged. `tools/combine.py`
stops when the combined row count differs from the sum of its inputs. A spot
check for one activation, EMSR773, which returns no rows when its
per-activation and combined row counts agree:

<!-- claim: the combined observed events hold every EMSR773 row.
WITH c AS (
  SELECT activation, count(*) AS n
  FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
  GROUP BY ALL),
o AS (
  SELECT activation, count(*) AS n
  FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-observed-event/emsr773-observed-event.parquet')
  GROUP BY ALL)
SELECT o.activation, o.n, c.n FROM o LEFT JOIN c USING (activation) WHERE c.n IS DISTINCT FROM o.n;
-->

<!-- query: no-rows -->
```sql
INSTALL spatial; LOAD spatial; INSTALL httpfs; LOAD httpfs;
WITH c AS (
  SELECT activation, count(*) AS n
  FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
  GROUP BY ALL),
o AS (
  SELECT activation, count(*) AS n
  FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-observed-event/emsr773-observed-event.parquet')
  GROUP BY ALL)
SELECT o.activation, o.n, c.n FROM o LEFT JOIN c USING (activation) WHERE c.n IS DISTINCT FROM o.n;
```

## Recipes (DuckDB)

Observed-event features by category and what they show:

```sql
SELECT category, notation, count(*) AS features
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/observed-events/observed-events.parquet')
GROUP BY ALL
ORDER BY features DESC
LIMIT 20;
```

Buildings graded destroyed, per country, first products only. `countries`
belongs to the activation, so the query keeps the activations of one country
only (an activation over five countries would add each building to all
five), and counts `Building point` rows only (`Building block` rows are
blocks of several buildings; some activations, such as EMSR671, have only
blocks):

```sql
SELECT countries[1] AS country, count(*) AS destroyed
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/combined/built-up-damage/built-up-damage.parquet')
WHERE damage_gra = 'Destroyed' AND monitoring_number = 0
  AND notation = 'Building point' AND len(countries) = 1
GROUP BY ALL
ORDER BY destroyed DESC
LIMIT 15;
```

## Tiles

Each PMTiles file has two layers: `<id>` with the features, and
`<id>-points` with one point per feature (only the styled columns), which the
styles draw below zoom 7 so that small polygons stay visible on a world map.
