# emsr702-facilities: agent guide

EMSR702, Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Vanuatu), activated 2023-10-24. AOIs: 08 Maewo.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR702_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 1
- `info`: `2411-Sports grounds` 1
- `dmg_src_name`: `Pleiades Neo` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-facilities/emsr702-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR702](../README.md).
- AOI outlines: `aoi_number` joins [emsr702-analysis-extent](../emsr702-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
