# emsr920-observed-event: agent guide

EMSR920, Wildfire in Huertgen Forest, Germany and Belgium (Germany, Belgium), activated 2026-08-14. AOIs: 01 Huertgen Forest, 02 Langenfeld, 03 Hautes - Fagnes.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR920_AOI01_DEL_PRODUCT_v2.zip`, `EMSR920_AOI01_GRA_PRODUCT_v1.zip`, `EMSR920_AOI02_DEL_MONIT01_v1.zip`, `EMSR920_AOI02_DEL_PRODUCT_v1.zip`, `EMSR920_AOI03_DEL_MONIT01_v1.zip`, `EMSR920_AOI03_DEL_MONIT02_v1.zip`, `EMSR920_AOI03_DEL_MONIT03_v1.zip`, `EMSR920_AOI03_DEL_MONIT04_v1.zip`, `EMSR920_AOI03_DEL_MONIT05_v1.zip`, `EMSR920_AOI03_DEL_PRODUCT_v1.zip`, `EMSR920_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 115; `observedEventP` 28; `observedEventL` 6
- `product_type`: `DEL` 81; `GRA` 68
- `event_type`: `8-Wildfire` 149
- `obj_desc`: `Forest Fire` 149
- `notation`: `Burnt area` 115; `Active Flames` 28; `Fire Fronts` 6
- `det_method`: `Semi-automatic extraction` 108; `Photo-interpretation` 41
- `dmg_src_name`: `WorldView-3` 64; `Sentinel-2` 52; `SPOT-6-7` 21; `GeoSat-2` 7; `<null>` 5

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-observed-event/emsr920-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR920](../README.md).
- AOI outlines: `aoi_number` joins [emsr920-analysis-extent](../emsr920-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR920' selects these rows.
