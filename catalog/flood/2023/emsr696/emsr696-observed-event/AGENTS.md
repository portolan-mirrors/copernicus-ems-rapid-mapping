# emsr696-observed-event: agent guide

EMSR696, Flood in Libya (Libya), activated 2023-09-12. AOIs: 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR696_AOI01_GRA_PRODUCT_v1.zip`, `EMSR696_AOI02_GRA_PRODUCT_v2.zip`, `EMSR696_AOI03_GRA_PRODUCT_v2.zip`, `EMSR696_AOI04_GRA_PRODUCT_v1.zip`, `EMSR696_AOI05_GRA_PRODUCT_v1.zip`, `EMSR696_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,843
- `product_type`: `GRA` 1,843
- `event_type`: `5-Flood` 1,839; `6-Mass Movement` 4
- `obj_desc`: `Flash flood` 1,836; `Landslide` 4; `Riverine flood` 3
- `notation`: `Flood trace` 1,233; `Flooded area` 606; `Not Applicable` 4
- `det_method`: `Photo-interpretation` 1,843
- `dmg_src_name`: `Pleiades-1A-1B` 1,177; `GeoEye-1` 663; `WorldView-2` 3

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-observed-event/emsr696-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR696](../README.md).
- AOI outlines: `aoi_number` joins [emsr696-analysis-extent](../emsr696-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR696' selects these rows.
