# emsr857-transportation: agent guide

EMSR857, Flood in  Mozambique and South Africa (Mozambique, South Africa), activated 2026-01-17. AOIs: 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR857_AOI11_GRA_MONIT01_v1.zip`, `EMSR857_AOI11_GRA_PRODUCT_v1.zip`, `EMSR857_AOI12_GRA_PRODUCT_v1.zip`, `EMSR857_AOI13_GRA_MONIT01_v1.zip`, `EMSR857_AOI14_GRA_PRODUCT_v1.zip`, `EMSR857_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,530
- `product_type`: `GRA` 4,530
- `notation`: `Not Applicable` 4,530
- `det_method`: `Photo-interpretation` 4,269; `Not Applicable` 261
- `damage_gra`: `Not Analysed` 2,235; `No visible damage` 2,208; `Damaged` 52; `Possibly damaged` 35
- `obj_type`: `211-Highways, Streets and Roads` 4,511; `212-Railways` 10; `213-Airfield` 9
- `info`: `21124-Cart Track` 4,143; `21122-Local Road` 343; `21121-Secondary Road` 25; `2121-Long-distance railways` 10; `2130-Airfield runways` 9
- `dmg_src_name`: `Legion` 4,097; `Not Applicable` 257; `WorldView-3` 66; `GeoEye-1` 57; `Pleiades Neo` 53
- `or_src_name`: `Open Street Map` 4,481; `ESRI World Imagery` 49

`damage_gra` = `Not Analysed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-transportation/emsr857-transportation.parquet')
WHERE "damage_gra" = 'Not Analysed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR857](../README.md).
- AOI outlines: `aoi_number` joins [emsr857-analysis-extent](../emsr857-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
