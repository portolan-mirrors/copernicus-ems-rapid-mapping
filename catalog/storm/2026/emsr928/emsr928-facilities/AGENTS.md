# emsr928-facilities: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 02 Cremona, 03 Sospiro.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 8
- `product_type`: `GRA` 8
- `notation`: `Not Applicable` 8
- `det_method`: `Photo-interpretation` 8
- `damage_gra`: `Damaged` 8
- `obj_type`: `23-Complex Constructions on Industrial Sites` 5; `24-Other Civil Engineering Works` 3
- `info`: `23022-Power plant constructions Solar` 5; `242-Other civil engineering works not elsewhere classified` 3
- `dmg_src_name`: `Plane Imagery` 8
- `or_src_name`: `ESRI World Imagery` 8

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-facilities/emsr928-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- AOI outlines: `aoi_number` joins [emsr928-analysis-extent](../emsr928-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
