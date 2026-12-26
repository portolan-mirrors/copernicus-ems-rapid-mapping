# emsr863-transportation: agent guide

EMSR863, Tropical Cyclone FYTIA in  Madagascar (Madagascar), activated 2026-02-02. AOIs: 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR863_AOI02_GRA_PRODUCT_v1.zip`, `EMSR863_AOI03_GRA_PRODUCT_v1.zip`, `EMSR863_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 255
- `product_type`: `GRA` 255
- `notation`: `Not Applicable` 255
- `det_method`: `Photo-interpretation` 166; `Not Applicable` 89
- `damage_gra`: `No visible damage` 233; `Possibly damaged` 21; `Damaged` 1
- `obj_type`: `211-Highways, Streets and Roads` 254; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 1
- `info`: `21124-Cart Track` 164; `21122-Local Road` 80; `21120-Primary Road` 10; `21510-Harbours` 1
- `dmg_src_name`: `Legion` 166; `Not Applicable` 89
- `or_src_name`: `Open Street Map` 255

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-transportation/emsr863-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR863](../README.md).
- AOI outlines: `aoi_number` joins [emsr863-analysis-extent](../emsr863-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
