# emsr762-observed-event: agent guide

EMSR762, Flood in Emilia-Romagna, Italy (Italy), activated 2024-09-18. AOIs: 01 Brisighella, 02 Idice, 03 Castel Bolognese, 04 Molinella, 06 Bagnacavallo, 07 Forli.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR762_AOI01_DEL_PRODUCT_v1.zip`, `EMSR762_AOI02_DEL_MONIT01_v2.zip`, `EMSR762_AOI02_DEL_PRODUCT_v1.zip`, `EMSR762_AOI03_DEL_MONIT01_v2.zip`, `EMSR762_AOI03_DEL_PRODUCT_v2.zip`, `EMSR762_AOI04_GRA_MONIT01_v1.zip`, `EMSR762_AOI04_GRA_PRODUCT_v1.zip`, `EMSR762_AOI06_GRA_PRODUCT_v1.zip`, `EMSR762_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,215; `observedEventA` 988; `maximumFloodExtentA` 380; `observedEventP` 1
- `product_type`: `DEL` 2,103; `GRA` 481
- `event_type`: `5-Flood` 1,369; `<null>` 1,215
- `obj_desc`: `Estimated Flood Depth` 1,215; `Riverine flood` 1,007; `Flash flood` 362
- `notation`: `<null>` 1,215; `Flooded area` 788; `Maximum flood extent` 380; `Flood trace` 200; `Dike breach` 1
- `det_method`: `Semi-automatic extraction` 2,103; `Photo-interpretation` 481
- `dmg_src_name`: `Not Applicable` 1,418; `Drone Imagery` 368; `COSMO-SkyMed Second Generation` 339; `RADARSAT-2` 237; `GeoEye-1` 112; `PAZ-1` 109; `PlanetScope` 1
- `value`: `<null>` 1,369; `Below 0.50` 740; `0.50 - 1.00` 290; `1.00 - 2.00` 141; `2.00 - 4.00` 34; `4.00 - 6.00` 10

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-observed-event/emsr762-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR762](../README.md).
- AOI outlines: `aoi_number` joins [emsr762-analysis-extent](../emsr762-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR762' selects these rows.
