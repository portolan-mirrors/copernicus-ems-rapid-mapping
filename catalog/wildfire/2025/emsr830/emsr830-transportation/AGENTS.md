# emsr830-transportation: agent guide

EMSR830, Wildfire in Campania, Italy (Italy), activated 2025-08-09. AOIs: 01 Terzigno.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR830_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 943
- `product_type`: `GRA` 943
- `notation`: `Not Applicable` 943
- `det_method`: `Not Applicable` 943
- `damage_gra`: `Not Analysed` 943
- `obj_type`: `211-Highways, Streets and Roads` 912; `212-Railways` 31
- `info`: `21122-Local Road` 465; `21124-Cart Track` 317; `2111-Highways` 91; `2121-Long-distance railways` 31; `21121-Secondary Road` 26; `21120-Primary Road` 13
- `dmg_src_name`: `Not Applicable` 943
- `or_src_name`: `Open Street Map` 943

`damage_gra` = `Not Analysed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-transportation/emsr830-transportation.parquet')
WHERE "damage_gra" = 'Not Analysed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR830](../README.md).
- AOI outlines: `aoi_number` joins [emsr830-analysis-extent](../emsr830-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
