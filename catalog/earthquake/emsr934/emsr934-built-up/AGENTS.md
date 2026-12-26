# emsr934-built-up: agent guide

EMSR934, Earthquake in Los Santos, Panama (Panama), activated 2026-10-09. AOIs: 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR934_AOI03_GRA_PRODUCT_v1.zip`, `EMSR934_AOI05_GRA_PRODUCT_v1.zip`, `EMSR934_AOI06_GRA_PRODUCT_v2.zip`, `EMSR934_AOI08_GRA_MONIT01_v1.zip`, `EMSR934_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 26
- `product_type`: `GRA` 26
- `notation`: `Building point` 26
- `det_method`: `Photo-interpretation` 26
- `damage_gra`: `Possibly damaged` 10; `Damaged` 10; `Destroyed` 6
- `obj_type`: `995-Unclassified` 15; `12-Non-residential Buildings` 8; `11-Residential Buildings` 3
- `info`: `997-Not Applicable` 18; `1263-School, university and research buildings` 3; `1274-Other buildings not elsewhere classified` 2; `122-Office buildings` 1; `1272-Buildings used as places of worship and for religious activities` 1; `123-Wholesale and retail trade buildings` 1
- `dmg_src_name`: `Pleiades Neo` 12; `GeoEye-1` 8; `<null>` 6
- `or_src_name`: `ESRI World Imagery` 13; `Open Street Map` 8; `Overture` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-built-up/emsr934-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR934](../README.md).
- AOI outlines: `aoi_number` joins [emsr934-analysis-extent](../emsr934-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR934' selects these rows.
