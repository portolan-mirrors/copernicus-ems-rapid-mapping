# emsr864-built-up: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI20_GRA_PRODUCT_v1.zip`, `EMSR864_AOI21_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5,176
- `product_type`: `GRA` 5,176
- `notation`: `Building point` 5,176
- `det_method`: `Photo-interpretation` 5,176
- `damage_gra`: `Damaged` 3,069; `Possibly damaged` 1,842; `Destroyed` 265
- `obj_type`: `11-Residential Buildings` 4,212; `12-Non-residential Buildings` 964
- `info`: `997-Not Applicable` 4,212; `127-Other non-residential buildings` 792; `125-Industrial buildings and warehouses` 77; `1251-Industrial buildings` 64; `123-Wholesale and retail trade buildings` 12; `1271-Non-residential farm buildings` 7; `1252-Reservoirs, silos and warehouses` 3; `1274-Other buildings not elsewhere classified` 2; `1262-Museums and libraries` 2; `1263-School, university and research buildings` 2; `1241-Communication buildings, stations, terminals and associated buildings` 1; `122-Office buildings` 1; `1211-Hotel buildings` 1
- `dmg_src_name`: `Legion` 5,176
- `or_src_name`: `Open Street Map` 3,485; `ESRI World Imagery` 981; `Legion` 710

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-built-up/emsr864-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- AOI outlines: `aoi_number` joins [emsr864-analysis-extent](../emsr864-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR864' selects these rows.
