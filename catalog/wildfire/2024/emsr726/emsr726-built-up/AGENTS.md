# emsr726-built-up: agent guide

EMSR726, Forest Fires in Toledo District, Belize (Belize), activated 2024-05-23. AOIs: 02 San Pedro Columbia, 04 Otoxha.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR726_AOI02_GRA_PRODUCT_v1.zip`, `EMSR726_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 97
- `product_type`: `GRA` 97
- `notation`: `Building block` 55; `Not Applicable` 38; `Built up area` 3; `Building footprint` 1
- `det_method`: `Not Applicable` 54; `Photo-interpretation` 43
- `damage_gra`: `Possibly damaged` 92; `Damaged` 4; `Destroyed` 1
- `obj_type`: `11-Residential Buildings` 88; `12-Non-residential Buildings` 9
- `info`: `997-Not Applicable` 96; `1252-Reservoirs, silos and warehouses` 1
- `dmg_src_name`: `WorldView-3` 54; `SPOT-6-7` 43
- `or_src_name`: `Open Street Map` 90; `Sentinel-2` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-built-up/emsr726-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR726](../README.md).
- AOI outlines: `aoi_number` joins [emsr726-analysis-extent](../emsr726-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR726' selects these rows.
