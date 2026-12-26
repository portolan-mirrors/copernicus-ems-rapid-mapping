# emsr751-facilities: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 2; `facilitiesL` 1
- `product_type`: `REF` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `obj_type`: `24-Other Civil Engineering Works` 2; `22-Pipelines, Communication and Electricity Lines` 1
- `info`: `2412-Other sport and recreation constructions` 1; `242-Other civil engineering works not elsewhere classified` 1; `2214-Long-distance electricity lines` 1
- `dmg_src_name`: `Not Applicable` 3
- `or_src_name`: `Open Street Map` 2; `Pleiades Neo` 1

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-facilities/emsr751-facilities.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
