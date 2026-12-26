# emsr867-observed-event: agent guide

EMSR867, Tropical Cyclone GEZANI-26 in Madagascar (Madagascar), activated 2026-02-11. AOIs: 01 Toamasina, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR867_AOI01_GRA_MONIT01_v1.zip`, `EMSR867_AOI01_GRA_PRODUCT_v3.zip`, `EMSR867_AOI03_GRA_MONIT01_v1.zip`, `EMSR867_AOI03_GRA_PRODUCT_v2.zip`, `EMSR867_AOI04_GRA_PRODUCT_v2.zip`, `EMSR867_AOI07_GRA_PRODUCT_v1.zip`, `EMSR867_AOI08_GRA_MONIT01_v1.zip`, `EMSR867_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 4,817
- `product_type`: `GRA` 4,817
- `event_type`: `5-Flood` 4,817
- `obj_desc`: `Riverine flood` 4,817
- `notation`: `Flooded area` 4,510; `Flood trace` 307
- `det_method`: `Semi-automatic extraction` 3,902; `Photo-interpretation` 915
- `dmg_src_name`: `Pleiades-1A-1B` 3,482; `WorldView-3` 750; `Legion` 585

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-observed-event/emsr867-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR867](../README.md).
- AOI outlines: `aoi_number` joins [emsr867-analysis-extent](../emsr867-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR867' selects these rows.
