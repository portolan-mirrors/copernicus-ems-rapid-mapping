# emsr782-facilities: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `997-Not Applicable` 1
- `dmg_src_name`: `Pleiades Neo` 1
- `or_src_name`: `ESRI World Imagery` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-facilities/emsr782-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- AOI outlines: `aoi_number` joins [emsr782-analysis-extent](../emsr782-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
