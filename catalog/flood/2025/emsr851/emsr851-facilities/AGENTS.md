# emsr851-facilities: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 07 Malwana, 09 Gampola.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI07_GRA_PRODUCT_v1.zip`, `EMSR851_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 6; `facilitiesL` 1
- `product_type`: `GRA` 7
- `notation`: `Not Applicable` 7
- `det_method`: `Photo-interpretation` 7
- `damage_gra`: `Possibly damaged` 7
- `obj_type`: `23-Complex Constructions on Industrial Sites` 6; `22-Pipelines, Communication and Electricity Lines` 1
- `info`: `2301-Constructions for mining or extraction` 6; `2214-Long-distance electricity lines` 1
- `dmg_src_name`: `GeoEye-1` 6; `GeoEye` 1
- `or_src_name`: `Open Street Map` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-facilities/emsr851-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- AOI outlines: `aoi_number` joins [emsr851-analysis-extent](../emsr851-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
