# emsr781-transportation: agent guide

EMSR781, Tropical Cyclone CHIDO in Mozambique (Mozambique), activated 2024-12-15. AOIs: 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR781_AOI03_GRA_PRODUCT_v1.zip`, `EMSR781_AOI04_GRA_PRODUCT_v1.zip`, `EMSR781_AOI05_GRA_PRODUCT_v2.zip`, `EMSR781_AOI06_GRA_PRODUCT_v1.zip`, `EMSR781_AOI07_GRA_PRODUCT_v1.zip`, `EMSR781_AOI08_GRA_PRODUCT_v1.zip`, `EMSR781_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,064
- `product_type`: `GRA` 1,064
- `notation`: `Not Applicable` 1,064
- `det_method`: `Photo-interpretation` 900; `Not Applicable` 164
- `damage_gra`: `No visible damage` 777; `Possibly damaged` 97; `Not Analysed` 90; `Damaged` 89; `Destroyed` 11
- `obj_type`: `211-Highways, Streets and Roads` 1,063; `213-Airfield` 1
- `info`: `21124-Cart Track` 520; `21122-Local Road` 467; `21121-Secondary Road` 64; `2111-Highways` 12; `2130-Airfield runways` 1
- `dmg_src_name`: `GeoEye-1` 623; `WorldView-3` 246; `Pleiades Neo` 91; `Not Applicable` 54; `WorldView-2` 32; `Pleiades-1A-1B` 18
- `or_src_name`: `Open Street Map` 948; `ESRI World Imagery` 105; `WorldView-3` 11

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-transportation/emsr781-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR781](../README.md).
- AOI outlines: `aoi_number` joins [emsr781-analysis-extent](../emsr781-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
