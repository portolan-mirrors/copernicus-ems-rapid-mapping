# emsr928-built-up: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI01_GRA_MONIT01_v1.zip`, `EMSR928_AOI01_GRA_PRODUCT_v1.zip`, `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_PRODUCT_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`, `EMSR928_AOI04_GRA_MONIT01_v1.zip`, `EMSR928_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 665
- `product_type`: `GRA` 665
- `notation`: `Building point` 665
- `det_method`: `Photo-interpretation` 624; `Not Applicable` 41
- `damage_gra`: `Damaged` 381; `Possibly damaged` 264; `Destroyed` 20
- `obj_type`: `12-Non-residential Buildings` 360; `11-Residential Buildings` 172; `995-Unclassified` 133
- `info`: `997-Not Applicable` 305; `127-Other non-residential buildings` 240; `1271-Non-residential farm buildings` 54; `1251-Industrial buildings` 28; `125-Industrial buildings and warehouses` 25; `1242-Garage buildings` 5; `1221-Institutional` 2; `1263-School, university and research buildings` 2; `123-Wholesale and retail trade buildings` 1; `1252-Reservoirs, silos and warehouses` 1; `1265-Sports halls` 1; `122-Office buildings` 1
- `dmg_src_name`: `Plane Imagery` 584; `Legion` 69; `Pleiades-1A-1B` 12
- `or_src_name`: `ESRI World Imagery` 328; `Overture` 192; `Open Street Map` 88; `Legion` 38; `Plane Imagery` 16; `Pleiades-1A-1B` 3

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-built-up/emsr928-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- AOI outlines: `aoi_number` joins [emsr928-analysis-extent](../emsr928-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR928' selects these rows.
