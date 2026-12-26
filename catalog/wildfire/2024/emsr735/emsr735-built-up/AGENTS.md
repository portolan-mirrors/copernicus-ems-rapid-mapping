# emsr735-built-up: agent guide

EMSR735, Wildfire in Kos, Greece (Greece), activated 2024-07-02. AOIs: 01 Kos.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR735_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5
- `product_type`: `GRA` 5
- `notation`: `Building point` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `12-Non-residential Buildings` 5
- `info`: `127-Other non-residential buildings` 5
- `dmg_src_name`: `GeoEye-1` 5
- `or_src_name`: `PlanetScope` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr735/emsr735-built-up/emsr735-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR735](../README.md).
- AOI outlines: `aoi_number` joins [emsr735-analysis-extent](../emsr735-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR735' selects these rows.
