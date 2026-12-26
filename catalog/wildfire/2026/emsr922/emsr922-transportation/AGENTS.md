# emsr922-transportation: agent guide

EMSR922, Wildfire in Montenegro and Bosnia and Herzegovina (Bosnia and Herzegovina, Montenegro), activated 2026-08-15. AOIs: 02 Gjerana, 04 Klopot Momce i Krzanja.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR922_AOI02_GRA_PRODUCT_v1.zip`, `EMSR922_AOI04_GRA_MONIT01_v1.zip`, `EMSR922_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1,013
- `product_type`: `GRA` 1,013
- `notation`: `Not Applicable` 1,013
- `det_method`: `Photo-interpretation` 1,013
- `damage_gra`: `No visible damage` 1,000; `Possibly damaged` 13
- `obj_type`: `211-Highways, Streets and Roads` 929; `212-Railways` 84
- `info`: `21122-Local Road` 561; `21124-Cart Track` 302; `2121-Long-distance railways` 84; `21120-Primary Road` 53; `21121-Secondary Road` 13
- `dmg_src_name`: `Legion` 1,013
- `or_src_name`: `Open Street Map` 993; `Legion` 20

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-transportation/emsr922-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR922](../README.md).
- AOI outlines: `aoi_number` joins [emsr922-analysis-extent](../emsr922-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
