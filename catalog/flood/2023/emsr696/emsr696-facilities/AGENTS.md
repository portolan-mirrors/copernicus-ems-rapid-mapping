# emsr696-facilities: agent guide

EMSR696, Flood in Libya (Libya), activated 2023-09-12. AOIs: 01 Derna, 02 Benghazi, 04 Al Bayda, 05 Shahat, 07 Susah.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR696_AOI01_GRA_PRODUCT_v1.zip`, `EMSR696_AOI02_GRA_PRODUCT_v2.zip`, `EMSR696_AOI04_GRA_PRODUCT_v1.zip`, `EMSR696_AOI05_GRA_PRODUCT_v1.zip`, `EMSR696_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 33; `facilitiesL` 8
- `product_type`: `GRA` 41
- `notation`: `Not Applicable` 40; `Storage Depot` 1
- `det_method`: `Photo-interpretation` 41
- `damage_gra`: `Possibly damaged` 31; `Destroyed` 7; `Damaged` 3
- `obj_type`: `24-Other Civil Engineering Works` 28; `22-Pipelines, Communication and Electricity Lines` 7; `215-Harbours, waterways, dams and other waterworks` 4; `23-Complex Constructions on Industrial Sites` 2
- `info`: `2411-Sports grounds` 14; `2412-Other sport and recreation constructions` 13; `2214-Long-distance electricity lines` 7; `2152-Dams` 3; `2301-Constructions for mining or extraction` 1; `23027-Power Substation` 1; `21512-Settling Basin` 1; `2420-Dump site` 1
- `dmg_src_name`: `Pleiades-1A-1B` 28; `GeoEye-1` 10; `WorldView-2` 3
- `or_src_name`: `Open Street Map` 30; `Pleiades-1A-1B` 5; `WorldView-2` 3; `ESRI World Imagery` 2; `GeoEye-1` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-facilities/emsr696-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR696](../README.md).
- AOI outlines: `aoi_number` joins [emsr696-analysis-extent](../emsr696-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
