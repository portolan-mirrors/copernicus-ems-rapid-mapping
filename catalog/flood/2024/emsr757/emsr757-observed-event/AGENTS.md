# emsr757-observed-event: agent guide

EMSR757, Flood in March, Morava Basins, Slovakia (Slovakia), activated 2024-09-13. AOIs: 01 Morava, 02 Myjava.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR757_AOI01_DEL_MONIT01_v1.zip`, `EMSR757_AOI01_DEL_MONIT02_v1.zip`, `EMSR757_AOI01_DEL_MONIT03_v1.zip`, `EMSR757_AOI01_DEL_PRODUCT_v1.zip`, `EMSR757_AOI02_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 21,360; `maximumFloodExtentA` 4,644; `observedEventA` 4,081
- `product_type`: `DEL` 30,085
- `event_type`: `<null>` 21,360; `5-Flood` 8,725
- `obj_desc`: `Estimated Flood Depth` 21,360; `Riverine flood` 8,725
- `notation`: `<null>` 21,360; `Maximum flood extent` 4,644; `Flooded area` 4,036; `Flood trace` 45
- `det_method`: `Semi-automatic extraction` 30,040; `Photo-interpretation` 45
- `dmg_src_name`: `Not Applicable` 18,559; `COSMO-SkyMed Second Generation` 9,980; `RADARSAT-2` 1,386; `Sentinel-1` 115; `Sentinel-2` 45
- `value`: `<null>` 8,725; `Below 0.50` 7,562; `0.50 - 1.00` 4,449; `2.00 - 4.00` 3,436; `1.00 - 2.00` 2,998; `4.00 - 6.00` 2,915

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr757/emsr757-observed-event/emsr757-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR757](../README.md).
- AOI outlines: `aoi_number` joins [emsr757-analysis-extent](../emsr757-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR757' selects these rows.
