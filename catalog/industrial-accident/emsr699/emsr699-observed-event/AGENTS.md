# emsr699-observed-event: agent guide

EMSR699, Industrial accident in Osijek, Croatia (Croatia), activated 2023-10-09. AOIs: 01 Brijest.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR699_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `GRA` 1
- `event_type`: `8-Wildfire` 1
- `obj_desc`: `Urban fires` 1
- `notation`: `Burnt area` 1
- `det_method`: `Photo-interpretation` 1
- `dmg_src_name`: `Pleiades Neo` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-observed-event/emsr699-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR699](../README.md).
- AOI outlines: `aoi_number` joins [emsr699-analysis-extent](../emsr699-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR699' selects these rows.
