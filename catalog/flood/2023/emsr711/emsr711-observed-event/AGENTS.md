# emsr711-observed-event: agent guide

EMSR711, Flood in southwestern France (France), activated 2023-12-14. AOIs: 01 Rochefort, 02 Saintes, 03 Angouleme.

Layers `observedEventA`, `waterExtentA`, `maximumWaterExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR711_AOI01_DEL_MONIT01_v1.zip`, `EMSR711_AOI01_DEL_PRODUCT_v2.zip`, `EMSR711_AOI01_FEP_PRODUCT_v1.zip`, `EMSR711_AOI02_DEL_MONIT01_v1.zip`, `EMSR711_AOI02_DEL_PRODUCT_v2.zip`, `EMSR711_AOI03_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 4,519; `waterExtentA` 3,760; `maximumWaterExtentA` 384
- `product_type`: `DEL` 8,040; `FEP` 623
- `event_type`: `5-Flood` 4,519; `<null>` 4,144
- `obj_desc`: `Riverine flood` 4,519; `Water Extent` 3,760; `Maximum Water Extent` 384
- `notation`: `Flooded area` 4,519; `997` 3,282; `Not Applicable` 862
- `det_method`: `Semi-automatic extraction` 8,663
- `dmg_src_name`: `Not Applicable` 4,144; `RADARSAT-2` 2,650; `COSMO-SkyMed` 990; `Sentinel-1` 623; `TERRASAR-X` 256

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr711/emsr711-observed-event/emsr711-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR711](../README.md).
- AOI outlines: `aoi_number` joins [emsr711-analysis-extent](../emsr711-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR711' selects these rows.
