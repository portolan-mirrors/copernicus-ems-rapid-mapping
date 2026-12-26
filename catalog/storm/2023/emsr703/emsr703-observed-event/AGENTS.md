# emsr703-observed-event: agent guide

EMSR703, Tropical cyclone OTIS-23 in Acapulco, Mexico (Mexico), activated 2023-10-26. AOIs: 01 Acapulco Coast, 02 Acapulco Inland.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR703_AOI01_GRA_MONIT01_v2.zip`, `EMSR703_AOI01_GRA_PRODUCT_v1.zip`, `EMSR703_AOI02_GRA_MONIT01_v2.zip`, `EMSR703_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10,075
- `product_type`: `GRA` 10,075
- `event_type`: `5-Flood` 9,801; `6-Mass Movement` 274
- `obj_desc`: `Flash flood` 8,367; `Riverine flood` 1,434; `Landslide` 274
- `notation`: `Flooded area` 8,928; `Flood trace` 873; `Not Applicable` 274
- `det_method`: `Semi-automatic extraction` 8,300; `Photo-interpretation` 1,775
- `dmg_src_name`: `Pleiades Neo` 10,008; `WorldView-3` 67

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-observed-event/emsr703-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR703](../README.md).
- AOI outlines: `aoi_number` joins [emsr703-analysis-extent](../emsr703-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR703' selects these rows.
