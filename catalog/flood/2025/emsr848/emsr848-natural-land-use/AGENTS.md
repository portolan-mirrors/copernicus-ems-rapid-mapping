# emsr848-natural-land-use: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 05 West Hue, 06 East Hue.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 12,254
- `product_type`: `REF` 12,254
- `notation`: `Not Applicable` 12,254
- `det_method`: `Not Applicable` 12,254
- `obj_type`: `3-Forests and Semi-natural Areas` 7,543; `2-Agricultural Areas` 2,049; `998-Other` 1,551; `4-Wetlands` 1,111
- `info`: `31-Forests` 4,514; `24-Heterogeneous agricultural areas` 2,049; `998-Other` 1,551; `311-Broad-leaved forest` 1,394; `32-Shrub and/or herbaceous vegetation association` 1,389; `411-Inland marshes` 1,111; `333-Sparsely vegetated areas` 231; `312-Coniferous forest` 15
- `dmg_src_name`: `Not Applicable` 12,254
- `or_src_name`: `Copernicus Global Land Cover` 12,254

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-natural-land-use/emsr848-natural-land-use.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
