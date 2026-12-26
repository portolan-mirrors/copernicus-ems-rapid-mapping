# emsr722-observed-event: agent guide

EMSR722, Flood in Saarland region, Germany (Germany), activated 2024-05-17. AOIs: 01 Blies, 02 Saar.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR722_AOI01_DEL_MONIT01_v1.zip`, `EMSR722_AOI01_DEL_MONIT02_v1.zip`, `EMSR722_AOI01_DEL_MONIT03_v1.zip`, `EMSR722_AOI01_DEL_MONIT04_v1.zip`, `EMSR722_AOI01_DEL_PRODUCT_v1.zip`, `EMSR722_AOI02_DEL_MONIT01_v2.zip`, `EMSR722_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 3,635; `maximumFloodExtentA` 1,578; `observedEventA` 766
- `product_type`: `DEL` 5,979
- `event_type`: `<null>` 3,635; `5-Flood` 2,344
- `obj_desc`: `Estimated Flood Depth` 3,635; `Riverine flood` 2,190; `Flash flood` 154
- `notation`: `<null>` 3,635; `Maximum flood extent` 1,578; `Flooded area` 766
- `det_method`: `Semi-automatic extraction` 5,979
- `dmg_src_name`: `Not Applicable` 5,213; `RADARSAT-2` 424; `COSMO-SkyMed Second Generation` 129; `Sentinel-1` 112; `TerraSAR-X` 101
- `value`: `<null>` 2,344; `Below 0.50` 1,412; `0.50 - 1.00` 1,259; `1.00 - 2.00` 715; `2.00 - 4.00` 219; `4.00 - 6.00` 30

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr722/emsr722-observed-event/emsr722-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR722](../README.md).
- AOI outlines: `aoi_number` joins [emsr722-analysis-extent](../emsr722-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR722' selects these rows.
