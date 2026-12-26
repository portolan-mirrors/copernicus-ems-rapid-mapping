# emsr866-observed-event: agent guide

EMSR866, Flood in New Aquitaine, France (France), activated 2026-02-11. AOIs: 01 Cognac, 02 Libourne, 03 Bergerac, 04 Perigueux, 05 Angouleme, 06 Bordeaux, 07 Fumel.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR866_AOI01_DEL_MONIT01_v1.zip`, `EMSR866_AOI01_DEL_PRODUCT_v2.zip`, `EMSR866_AOI02_DEL_MONIT01_v2.zip`, `EMSR866_AOI02_DEL_PRODUCT_v2.zip`, `EMSR866_AOI03_DEL_MONIT01_v1.zip`, `EMSR866_AOI03_DEL_PRODUCT_v2.zip`, `EMSR866_AOI04_DEL_MONIT01_v1.zip`, `EMSR866_AOI04_DEL_PRODUCT_v2.zip`, `EMSR866_AOI05_DEL_MONIT01_v2.zip`, `EMSR866_AOI05_DEL_PRODUCT_v3.zip`, `EMSR866_AOI06_DEL_MONIT01_v3.zip`, `EMSR866_AOI06_DEL_PRODUCT_v1.zip`, `EMSR866_AOI07_DEL_MONIT01_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 132,506; `modelledEventA` 44,598; `maximumFloodExtentA` 24,899; `observedEventA` 17,990
- `product_type`: `DEL` 219,993
- `event_type`: `<null>` 132,506; `5-Flood` 87,487
- `obj_desc`: `Estimated Flood Depth` 132,506; `Riverine flood` 87,487
- `notation`: `<null>` 132,506; `Flooded area` 62,790; `Maximum flood extent` 24,697
- `det_method`: `Modelling` 202,003; `Semi-automatic extraction` 17,990
- `dmg_src_name`: `Not Applicable` 202,003; `Sentinel-1` 10,384; `TerraSAR-X` 5,413; `RADARSAT-2` 1,374; `COSMO-SkyMed Second Generation` 819
- `value`: `<null>` 87,487; `Below 0.50` 57,310; `0.50 to 1.00` 21,501; `2.00 to 4.00` 21,356; `Above 4.00` 16,377; `1.00 to 2.00` 15,962

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr866/emsr866-observed-event/emsr866-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR866](../README.md).
- AOI outlines: `aoi_number` joins [emsr866-analysis-extent](../emsr866-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR866' selects these rows.
