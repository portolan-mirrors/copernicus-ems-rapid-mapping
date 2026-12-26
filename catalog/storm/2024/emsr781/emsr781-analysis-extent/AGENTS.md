# emsr781-analysis-extent: agent guide

EMSR781, Tropical Cyclone CHIDO in Mozambique (Mozambique), activated 2024-12-15. AOIs: 01 Pemba, 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR781_AOI01_DEL_PRODUCT_v1.zip`, `EMSR781_AOI03_GRA_PRODUCT_v1.zip`, `EMSR781_AOI04_GRA_PRODUCT_v1.zip`, `EMSR781_AOI05_GRA_PRODUCT_v2.zip`, `EMSR781_AOI06_GRA_PRODUCT_v1.zip`, `EMSR781_AOI07_GRA_PRODUCT_v1.zip`, `EMSR781_AOI08_GRA_PRODUCT_v1.zip`, `EMSR781_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 101; `areaOfInterestA` 8
- `product_type`: `GRA` 106; `DEL` 3
- `obj_type`: `Not Analysed` 83; `Image Footprint` 17; `<null>` 8; `Not Analysed - No data` 1
- `or_src_name`: `WorldView-3` 71; `Pleiades-1A-1B` 12; `<null>` 8; `Not Applicable` 7; `ESRI World Imagery` 3; `GeoEye-1` 3; `WorldView-2` 2; `Sentinel-2` 1; `Pleiades Neo` 1; `RADARSAT-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-analysis-extent/emsr781-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR781](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR781' selects this activation's. Not in it: `imageFootprintA`.
