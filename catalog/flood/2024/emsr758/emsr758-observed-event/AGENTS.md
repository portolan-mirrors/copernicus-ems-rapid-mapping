# emsr758-observed-event: agent guide

EMSR758, Flood in Galati and Vaslui counties, Romania (Romania), activated 2024-09-14. AOIs: 03 Pechea.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR758_AOI03_DEL_MONIT01_v1.zip`, `EMSR758_AOI03_DEL_PRODUCT_v1.zip`, `EMSR758_AOI03_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 611; `observedEventA` 476; `maximumFloodExtentA` 180
- `product_type`: `DEL` 1,159; `FEP` 108
- `event_type`: `5-Flood` 656; `<null>` 611
- `obj_desc`: `Estimated Flood Depth` 611; `Flash flood` 417; `Riverine flood` 239
- `notation`: `<null>` 611; `Flooded area` 476; `Maximum flood extent` 180
- `det_method`: `Semi-automatic extraction` 1,267
- `dmg_src_name`: `Not Applicable` 791; `COSMO-SkyMed Second Generation` 237; `PAZ-1` 131; `Sentinel-1` 108
- `value`: `<null>` 656; `Below 0.50` 449; `0.50 - 1.00` 118; `1.00 - 2.00` 41; `2.00 - 4.00` 3

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr758/emsr758-observed-event/emsr758-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR758](../README.md).
- AOI outlines: `aoi_number` joins [emsr758-analysis-extent](../emsr758-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR758' selects these rows.
