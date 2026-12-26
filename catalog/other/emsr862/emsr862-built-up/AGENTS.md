# emsr862-built-up: agent guide

EMSR862, Olympic Winter Games in Italy (Italy), activated 2026-01-29. AOIs: 01 Bormio, 03 Lecco, 04 Santa Giulia.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR862_AOI01_REF_PRODUCT_v1.zip`, `EMSR862_AOI03_REF_PRODUCT_v1.zip`, `EMSR862_AOI04_REF_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5
- `product_type`: `REF` 5
- `notation`: `Building point` 3; `Not Applicable` 2
- `det_method`: `Photo-interpretation` 3; `Not Applicable` 2
- `obj_type`: `12-Non-residential Buildings` 4; `11-Residential Buildings` 1
- `info`: `127-Other non-residential buildings` 4; `997-Not Applicable` 1
- `dmg_src_name`: `Not Applicable` 5
- `or_src_name`: `Legion` 3; `WorldView-3` 2

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-built-up/emsr862-built-up.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR862](../README.md).
- AOI outlines: `aoi_number` joins [emsr862-analysis-extent](../emsr862-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR862' selects these rows.
