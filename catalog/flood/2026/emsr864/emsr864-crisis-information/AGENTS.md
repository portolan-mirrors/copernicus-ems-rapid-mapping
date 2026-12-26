# emsr864-crisis-information: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 19 Marinha Grande North, 20 Marinha Grande South, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI20_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 558
- `product_type`: `GRA` 558
- `obj_desc`: `Blocked road / interruption` 558
- `notation`: `Not Applicable` 558
- `det_method`: `Photo-interpretation` 558
- `obj_type`: `Physical Barrier` 558
- `dmg_src_name`: `Legion` 558
- `or_src_name`: `Legion` 558

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-crisis-information/emsr864-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- AOI outlines: `aoi_number` joins [emsr864-analysis-extent](../emsr864-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
