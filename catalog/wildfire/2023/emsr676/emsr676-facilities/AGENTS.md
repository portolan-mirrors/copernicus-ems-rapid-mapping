# emsr676-facilities: agent guide

EMSR676, Wildfire in Aigio, Peloponnese, Greece (Greece), activated 2023-07-24. AOIs: 01 Aigio.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR676_AOI01_GRA_MONIT01_v1.zip`, `EMSR676_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 6
- `product_type`: `GRA` 6
- `notation`: `Not Applicable` 6
- `det_method`: `Photo-interpretation` 6
- `damage_gra`: `Possibly damaged` 6
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 6
- `info`: `2214-Long-distance electricity lines` 6
- `dmg_src_name`: `SPOT-6-7` 3; `Pleiades-1A-1B` 3
- `or_src_name`: `Open Street Map` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-facilities/emsr676-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR676](../README.md).
- AOI outlines: `aoi_number` joins [emsr676-analysis-extent](../emsr676-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
