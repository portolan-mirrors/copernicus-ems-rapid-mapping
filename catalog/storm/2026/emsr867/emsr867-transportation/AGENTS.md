# emsr867-transportation: agent guide

EMSR867, Tropical Cyclone GEZANI-26 in Madagascar (Madagascar), activated 2026-02-11. AOIs: 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR867_AOI01_GRA_MONIT01_v1.zip`, `EMSR867_AOI01_GRA_PRODUCT_v3.zip`, `EMSR867_AOI02_GRA_PRODUCT_v2.zip`, `EMSR867_AOI03_GRA_MONIT01_v1.zip`, `EMSR867_AOI03_GRA_PRODUCT_v2.zip`, `EMSR867_AOI04_GRA_PRODUCT_v2.zip`, `EMSR867_AOI07_GRA_PRODUCT_v1.zip`, `EMSR867_AOI08_GRA_MONIT01_v1.zip`, `EMSR867_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,616; `transportationA` 7
- `product_type`: `GRA` 5,623
- `notation`: `Not Applicable` 5,623
- `det_method`: `Photo-interpretation` 5,507; `Not Applicable` 116
- `damage_gra`: `No visible damage` 5,166; `Not Analysed` 282; `Possibly damaged` 158; `Destroyed` 10; `Damaged` 7
- `obj_type`: `211-Highways, Streets and Roads` 5,399; `212-Railways` 206; `213-Airfield` 18
- `info`: `21122-Local Road` 3,757; `21124-Cart Track` 980; `21120-Primary Road` 364; `21121-Secondary Road` 292; `2121-Long-distance railways` 204; `2130-Airfield runways` 18; `997-Not Applicable` 8
- `dmg_src_name`: `Pleiades-1A-1B` 3,128; `Legion` 2,131; `WorldView-3` 302; `Not Applicable` 62
- `or_src_name`: `Open Street Map` 5,606; `ESRI World Imagery` 17

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-transportation/emsr867-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR867](../README.md).
- AOI outlines: `aoi_number` joins [emsr867-analysis-extent](../emsr867-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
