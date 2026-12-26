# emsr852-transportation: agent guide

EMSR852, Wildfire in New Caledonia (France, New Caledonia), activated 2025-12-07. AOIs: 01 Isle of Pines.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR852_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 251
- `product_type`: `GRA` 251
- `notation`: `Not Applicable` 251
- `det_method`: `Photo-interpretation` 251
- `damage_gra`: `No visible damage` 249; `Possibly damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 249; `213-Airfield` 2
- `info`: `21124-Cart Track` 162; `21122-Local Road` 54; `21120-Primary Road` 33; `2130-Airfield runways` 2
- `dmg_src_name`: `Legion` 251
- `or_src_name`: `Open Street Map` 251

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-transportation/emsr852-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR852](../README.md).
- AOI outlines: `aoi_number` joins [emsr852-analysis-extent](../emsr852-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
