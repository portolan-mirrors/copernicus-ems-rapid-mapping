# emsr916-built-up: agent guide

EMSR916, Earthquake in Colombia (Colombia), activated 2026-08-10. AOIs: 01 Northern Cali, 02 Pereira, 03 Cali Center, 04 Quibdo Centre, 05 Istmina, 06 Buenaventura.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR916_AOI01_GRA_PRODUCT_v2.zip`, `EMSR916_AOI02_GRA_PRODUCT_v1.zip`, `EMSR916_AOI03_GRA_PRODUCT_v1.zip`, `EMSR916_AOI04_GRA_PRODUCT_v1.zip`, `EMSR916_AOI05_GRA_PRODUCT_v1.zip`, `EMSR916_AOI06_GRA_MONIT01_v2.zip`, `EMSR916_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 878
- `product_type`: `GRA` 878
- `notation`: `Building point` 878
- `det_method`: `Photo-interpretation` 878
- `damage_gra`: `Damaged` 394; `Destroyed` 350; `Possibly damaged` 134
- `obj_type`: `11-Residential Buildings` 855; `12-Non-residential Buildings` 23
- `info`: `997-Not Applicable` 855; `127-Other non-residential buildings` 21; `1263-School, university and research buildings` 2
- `dmg_src_name`: `Pleiades Neo` 659; `Pleiades-1A-1B` 203; `SkySat` 16
- `or_src_name`: `Pleiades Neo` 591; `Pleiades-1A-1B` 270; `Overture` 17

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-built-up/emsr916-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR916](../README.md).
- AOI outlines: `aoi_number` joins [emsr916-analysis-extent](../emsr916-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR916' selects these rows.
