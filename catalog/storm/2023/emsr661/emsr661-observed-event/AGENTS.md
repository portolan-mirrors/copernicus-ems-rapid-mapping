# emsr661-observed-event: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI01_DEL_PRODUCT_v2.zip`, `EMSR661_AOI01_GRA_PRODUCT_v1.zip`, `EMSR661_AOI02_DEL_PRODUCT_v1.zip`, `EMSR661_AOI02_GRA_PRODUCT_v1.zip`, `EMSR661_AOI03_DEL_PRODUCT_v2.zip`, `EMSR661_AOI03_GRA_PRODUCT_v1.zip`, `EMSR661_AOI04_GRA_PRODUCT_v1.zip`, `EMSR661_AOI05_DEL_PRODUCT_v1.zip`, `EMSR661_AOI05_GRA_PRODUCT_v1.zip`, `EMSR661_AOI06_DEL_PRODUCT_v1.zip`, `EMSR661_AOI06_GRA_PRODUCT_v1.zip`, `EMSR661_AOI07_DEL_PRODUCT_v2.zip`, `EMSR661_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,045
- `product_type`: `DEL` 1,139; `GRA` 906
- `event_type`: `5-Flood` 2,044; `3-Storm` 1
- `obj_desc`: `Flash flood` 2,044; `Tropical Cyclone, Hurricane, Typhoon` 1
- `notation`: `Flooded area` 1,870; `Flood trace` 174; `Not Applicable` 1
- `det_method`: `Semi-automatic extraction` 1,090; `Photo-interpretation` 955
- `dmg_src_name`: `COSMO-SkyMed` 1,139; `Pleiades-1A-1B` 870; `Pleiades Neo` 36

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-observed-event/emsr661-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- AOI outlines: `aoi_number` joins [emsr661-analysis-extent](../emsr661-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR661' selects these rows.
