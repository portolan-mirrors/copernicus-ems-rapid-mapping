# emsr928-observed-event: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI01_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_PRODUCT_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`, `EMSR928_AOI04_GRA_MONIT01_v1.zip`, `EMSR928_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,666
- `product_type`: `GRA` 2,666
- `event_type`: `998-Other` 2,666
- `obj_desc`: `Other` 2,666
- `notation`: `Loss of tree cover` 2,666
- `det_method`: `Photo-interpretation` 2,666
- `dmg_src_name`: `Plane Imagery` 2,659; `Legion` 7

`notation` = `Loss of tree cover` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-observed-event/emsr928-observed-event.parquet')
WHERE "notation" = 'Loss of tree cover'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- AOI outlines: `aoi_number` joins [emsr928-analysis-extent](../emsr928-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR928' selects these rows.
