# emsr781-facilities: agent guide

EMSR781, Tropical Cyclone CHIDO in Mozambique (Mozambique), activated 2024-12-15. AOIs: 05 Mecufi, 06 Chiure.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR781_AOI05_GRA_PRODUCT_v2.zip`, `EMSR781_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 2
- `product_type`: `GRA` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Photo-interpretation` 1; `Not Applicable` 1
- `damage_gra`: `Damaged` 2
- `obj_type`: `24-Other Civil Engineering Works` 2
- `info`: `2411-Sports grounds` 2
- `dmg_src_name`: `GeoEye-1` 1; `Pleiades Neo` 1
- `or_src_name`: `Open Street Map` 2

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-facilities/emsr781-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR781](../README.md).
- AOI outlines: `aoi_number` joins [emsr781-analysis-extent](../emsr781-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
