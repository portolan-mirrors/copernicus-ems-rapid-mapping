# emsr814-built-up: agent guide

EMSR814, Earthquake in Guatemala (Guatemala), activated 2025-07-09. AOIs: 03 Santa maria de Jesus, 12 Palin, 15 Santa maria de Jesus East.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR814_AOI03_GRA_PRODUCT_v1.zip`, `EMSR814_AOI12_GRA_MONIT01_v1.zip`, `EMSR814_AOI12_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_PRODUCT_v2.zip`, `EMSR814_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 14
- `product_type`: `GRA` 14
- `notation`: `Building point` 14
- `det_method`: `Photo-interpretation` 14
- `damage_gra`: `Possibly damaged` 13; `Destroyed` 1
- `obj_type`: `12-Non-residential Buildings` 13; `11-Residential Buildings` 1
- `info`: `127-Other non-residential buildings` 12; `1272-Buildings used as places of worship and for religious activities` 1; `997-Not Applicable` 1
- `dmg_src_name`: `Pleiades Neo` 12; `Pleiades-1A-1B` 1; `WorldView-2` 1
- `or_src_name`: `Pleiades-1A-1B` 12; `Open Street Map` 1; `ESRI World Imagery` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-built-up/emsr814-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR814](../README.md).
- AOI outlines: `aoi_number` joins [emsr814-analysis-extent](../emsr814-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR814' selects these rows.
