# emsr862-facilities: agent guide

EMSR862, Olympic Winter Games in Italy (Italy), activated 2026-01-29. AOIs: 01 Bormio, 02 Tirano, 03 Lecco, 04 Santa Giulia.

Layers `facilitiesA`, `facilitiesP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR862_AOI01_REF_PRODUCT_v1.zip`, `EMSR862_AOI02_REF_PRODUCT_v2.zip`, `EMSR862_AOI03_REF_PRODUCT_v1.zip`, `EMSR862_AOI04_REF_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 20; `facilitiesP` 1
- `product_type`: `REF` 21
- `notation`: `Not Applicable` 21
- `det_method`: `Not Applicable` 18; `Photo-interpretation` 3
- `obj_type`: `24-Other Civil Engineering Works` 21
- `info`: `242-Other civil engineering works not elsewhere classified` 18; `241-Sport and recreation constructions` 3
- `dmg_src_name`: `Not Applicable` 21
- `or_src_name`: `Legion` 15; `WorldView-3` 6

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-facilities/emsr862-facilities.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR862](../README.md).
- AOI outlines: `aoi_number` joins [emsr862-analysis-extent](../emsr862-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
