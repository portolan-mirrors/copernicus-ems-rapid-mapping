# emsr743-facilities: agent guide

EMSR743, Wildfire in Central Greece, Greece (Greece), activated 2024-07-30. AOIs: 01 Petries.

Layers `facilitiesP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR743_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesP` 7
- `product_type`: `GRA` 7
- `notation`: `Not Applicable` 7
- `det_method`: `Photo-interpretation` 7
- `damage_gra`: `Possibly damaged` 7
- `obj_type`: `23-Complex Constructions on Industrial Sites` 7
- `info`: `23024-Power plant constructionsÂ Wind` 6; `2301-Constructions for mining or extraction` 1
- `dmg_src_name`: `GeoEye-1` 7
- `or_src_name`: `ESRI World Imagery` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-facilities/emsr743-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR743](../README.md).
- AOI outlines: `aoi_number` joins [emsr743-analysis-extent](../emsr743-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
