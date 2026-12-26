# emsr863-observed-event: agent guide

EMSR863, Tropical Cyclone FYTIA in  Madagascar (Madagascar), activated 2026-02-02. AOIs: 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR863_AOI02_GRA_PRODUCT_v1.zip`, `EMSR863_AOI03_GRA_PRODUCT_v1.zip`, `EMSR863_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,759
- `product_type`: `GRA` 1,759
- `event_type`: `5-Flood` 1,759
- `obj_desc`: `Riverine flood` 1,759
- `notation`: `Flooded area` 1,615; `Flood trace` 144
- `det_method`: `Semi-automatic extraction` 1,737; `Photo-interpretation` 22
- `dmg_src_name`: `Legion` 1,759

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-observed-event/emsr863-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR863](../README.md).
- AOI outlines: `aoi_number` joins [emsr863-analysis-extent](../emsr863-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR863' selects these rows.
