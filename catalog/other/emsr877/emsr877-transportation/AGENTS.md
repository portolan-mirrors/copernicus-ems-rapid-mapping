# emsr877-transportation: agent guide

EMSR877, Public Event in Burgenland, Austria (Austria), activated 2026-05-26. AOIs: 01 Pannonia Fields II.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR877_AOI01_GRA_MONIT01_v2.zip`, `EMSR877_AOI01_GRA_MONIT02_v2.zip`, `EMSR877_AOI01_GRA_MONIT03_v1.zip`, `EMSR877_AOI01_GRA_MONIT04_v1.zip`, `EMSR877_AOI01_GRA_MONIT05_v2.zip`, `EMSR877_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,313
- `product_type`: `GRA` 2,313
- `notation`: `Not Applicable` 2,313
- `det_method`: `Photo-interpretation` 2,313
- `damage_gra`: `No visible damage` 2,004; `Not Analysed` 309
- `obj_type`: `211-Highways, Streets and Roads` 2,313
- `info`: `997-Not Applicable` 2,313
- `dmg_src_name`: `Pleiades Neo` 2,313
- `or_src_name`: `Open Street Map` 1,839; `Pleiades Neo` 474

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr877/emsr877-transportation/emsr877-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR877](../README.md).
- AOI outlines: `aoi_number` joins [emsr877-analysis-extent](../emsr877-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
