# emsr661-facilities: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 01 Sittwe City, 03 Ponnagyun, 07 Myebon.

Layers `facilitiesP`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI01_GRA_PRODUCT_v1.zip`, `EMSR661_AOI03_GRA_PRODUCT_v1.zip`, `EMSR661_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesP` 5; `facilitiesA` 3
- `product_type`: `GRA` 8
- `notation`: `Not Applicable` 8
- `det_method`: `Photo-interpretation` 8
- `damage_gra`: `Damaged` 7; `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 7; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `242-Other civil engineering works not elsewhere classified` 5; `2411-Sports grounds` 2; `2152-Dams` 1
- `dmg_src_name`: `Pleiades-1A-1B` 8
- `or_src_name`: `WorldView-3` 5; `Open Street Map` 3

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-facilities/emsr661-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- AOI outlines: `aoi_number` joins [emsr661-analysis-extent](../emsr661-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
