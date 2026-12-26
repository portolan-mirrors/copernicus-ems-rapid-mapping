# emsr695-built-up: agent guide

EMSR695, Earthquake in Marrakesh-Safi Region, Morocco (Morocco), activated 2023-09-09. AOIs: 01 Tamarirt, 02 Amizmiz, 03 Asni, 04 Assakoui-Ighil, 05 Aourir, 06 Imzilene, 07 Talat-NYaaqoub, 08 Tahnaout.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR695_AOI01_GRA_PRODUCT_v1.zip`, `EMSR695_AOI02_GRA_PRODUCT_v1.zip`, `EMSR695_AOI03_GRA_PRODUCT_v4.zip`, `EMSR695_AOI04_GRA_PRODUCT_v3.zip`, `EMSR695_AOI05_GRA_PRODUCT_v2.zip`, `EMSR695_AOI06_GRA_PRODUCT_v2.zip`, `EMSR695_AOI07_GRA_PRODUCT_v2.zip`, `EMSR695_AOI08_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,663
- `product_type`: `GRA` 1,663
- `notation`: `Building point` 1,663
- `det_method`: `Photo-interpretation` 906; `Not Applicable` 757
- `damage_gra`: `Destroyed` 668; `Damaged` 578; `Possibly damaged` 417
- `obj_type`: `11-Residential Buildings` 1,416; `995-Unclassified` 239; `12-Non-residential Buildings` 8
- `info`: `997-Not Applicable` 1,660; `1211-Hotel buildings` 1; `123-Wholesale and retail trade buildings` 1; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `WorldView-3` 937; `Pleiades-1A-1B` 633; `Other` 93
- `or_src_name`: `ESRI World Imagery` 560; `Pleiades-1A-1B` 425; `WorldView-3` 366; `Open Street Map` 312

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-built-up/emsr695-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR695](../README.md).
- AOI outlines: `aoi_number` joins [emsr695-analysis-extent](../emsr695-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR695' selects these rows.
