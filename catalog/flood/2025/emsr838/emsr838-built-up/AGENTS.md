# emsr838-built-up: agent guide

EMSR838, Flood in Pakistan (Pakistan), activated 2025-08-29. AOIs: 10 Daggar, 11 Wakeel Abad.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR838_AOI10_GRA_PRODUCT_v1.zip`, `EMSR838_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,699
- `product_type`: `GRA` 2,699
- `notation`: `Building point` 2,699
- `det_method`: `Photo-interpretation` 2,635; `Not Applicable` 64
- `damage_gra`: `Possibly damaged` 2,658; `Damaged` 28; `Destroyed` 13
- `obj_type`: `11-Residential Buildings` 2,620; `12-Non-residential Buildings` 79
- `info`: `997-Not Applicable` 2,620; `127-Other non-residential buildings` 68; `1274-Other buildings not elsewhere classified` 10; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `Pleiades Neo` 2,699
- `or_src_name`: `Pleiades Neo` 2,094; `ESRI World Imagery` 605

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-built-up/emsr838-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR838](../README.md).
- AOI outlines: `aoi_number` joins [emsr838-analysis-extent](../emsr838-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR838' selects these rows.
