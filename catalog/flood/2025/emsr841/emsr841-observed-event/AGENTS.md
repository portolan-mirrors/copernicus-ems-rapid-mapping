# emsr841-observed-event: agent guide

EMSR841, Flood in Vasternorrland County, Sweden (Sweden), activated 2025-09-11. AOIs: 01 Gottne.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR841_AOI01_DEL_MONIT01_v1.zip`, `EMSR841_AOI01_DEL_MONIT02_v1.zip`, `EMSR841_AOI01_DEL_PRODUCT_v1.zip`, `EMSR841_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,675; `maximumFloodExtentA` 862; `observedEventA` 717
- `product_type`: `DEL` 3,046; `FEP` 208
- `event_type`: `<null>` 1,675; `5-Flood` 1,579
- `obj_desc`: `Estimated Flood Depth` 1,675; `Riverine flood` 1,579
- `notation`: `<null>` 1,675; `Maximum flood extent` 862; `Flooded area` 717
- `det_method`: `Semi-automatic extraction` 3,046; `Automatic extraction` 208
- `dmg_src_name`: `Not Applicable` 2,537; `ICEYE` 397; `Sentinel-1` 215; `COSMO-SkyMed Second Generation` 105
- `value`: `<null>` 1,579; `Below 0.50` 720; `1.00 - 2.00` 323; `0.50 - 1.00` 305; `2.00 - 4.00` 187; `4.00 - 6.00` 140

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr841/emsr841-observed-event/emsr841-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR841](../README.md).
- AOI outlines: `aoi_number` joins [emsr841-analysis-extent](../emsr841-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR841' selects these rows.
