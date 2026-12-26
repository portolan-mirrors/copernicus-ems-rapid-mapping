# emsr762-analysis-extent: agent guide

EMSR762, Flood in Emilia-Romagna, Italy (Italy), activated 2024-09-18. AOIs: 01 Brisighella, 02 Idice, 03 Castel Bolognese, 04 Molinella, 06 Bagnacavallo, 07 Forli.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR762_AOI01_DEL_PRODUCT_v1.zip`, `EMSR762_AOI02_DEL_MONIT01_v2.zip`, `EMSR762_AOI02_DEL_PRODUCT_v1.zip`, `EMSR762_AOI03_DEL_MONIT01_v2.zip`, `EMSR762_AOI03_DEL_PRODUCT_v2.zip`, `EMSR762_AOI04_GRA_MONIT01_v1.zip`, `EMSR762_AOI04_GRA_PRODUCT_v1.zip`, `EMSR762_AOI06_GRA_PRODUCT_v1.zip`, `EMSR762_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 32; `areaOfInterestA` 9
- `product_type`: `GRA` 25; `DEL` 16
- `obj_type`: `Image Footprint` 23; `<null>` 9; `Not Analysed - No data` 5; `Not Analysed` 4
- `or_src_name`: `<null>` 9; `GeoEye-1` 9; `Drone Imagery` 7; `Sentinel-2` 5; `RADARSAT-2` 3; `PlanetScope` 3; `Pleiades-1A-1B` 2; `PAZ-1` 2; `COSMO-SkyMed Second Generation` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-analysis-extent/emsr762-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR762](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR762' selects this activation's. Not in it: `imageFootprintA`.
