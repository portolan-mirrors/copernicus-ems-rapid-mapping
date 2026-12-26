# emsr864-transportation: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI20_GRA_PRODUCT_v1.zip`, `EMSR864_AOI21_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 9,945
- `product_type`: `GRA` 9,945
- `notation`: `Not Applicable` 9,945
- `det_method`: `Photo-interpretation` 9,945
- `damage_gra`: `No visible damage` 9,252; `Possibly damaged` 691; `Damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 9,901; `212-Railways` 44
- `info`: `21122-Local Road` 5,782; `21124-Cart Track` 2,199; `21121-Secondary Road` 799; `21120-Primary Road` 618; `2111-Highways` 489; `2121-Long-distance railways` 58
- `dmg_src_name`: `Legion` 9,945
- `or_src_name`: `Open Street Map` 9,297; `ESRI World Imagery` 331; `Legion` 317

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-transportation/emsr864-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- AOI outlines: `aoi_number` joins [emsr864-analysis-extent](../emsr864-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
