# emsr729-facilities: agent guide

EMSR729, Wildfire in Greece (Greece), activated 2024-06-19. AOIs: 01 Koropi.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR729_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 2; `facilitiesA` 1
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 3
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 2; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2214-Long-distance electricity lines` 2; `23022-Power plant constructionsÂ Solar` 1
- `dmg_src_name`: `WorldView-3` 3
- `or_src_name`: `Open Street Map` 2; `ESRI World Imagery` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr729/emsr729-facilities/emsr729-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR729](../README.md).
- AOI outlines: `aoi_number` joins [emsr729-analysis-extent](../emsr729-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
