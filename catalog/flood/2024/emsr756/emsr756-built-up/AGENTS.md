# emsr756-built-up: agent guide

EMSR756, Flood in South West Poland (Poland, Czechia), activated 2024-09-13. AOIs: 13 Klodzko, 14 Bystrzyca Klodzca, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR756_AOI13_GRA_PRODUCT_v1.zip`, `EMSR756_AOI14_GRA_PRODUCT_v1.zip`, `EMSR756_AOI15_GRA_MONIT01_v1.zip`, `EMSR756_AOI15_GRA_PRODUCT_v1.zip`, `EMSR756_AOI16_GRA_PRODUCT_v1.zip`, `EMSR756_AOI17_GRA_PRODUCT_v1.zip`, `EMSR756_AOI18_GRA_PRODUCT_v1.zip`, `EMSR756_AOI19_GRA_MONIT01_v1.zip`, `EMSR756_AOI19_GRA_PRODUCT_v1.zip`, `EMSR756_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,972
- `product_type`: `GRA` 2,972
- `notation`: `Building point` 2,972
- `det_method`: `Photo-interpretation` 2,961; `Not Applicable` 11
- `damage_gra`: `Possibly damaged` 1,953; `Damaged` 923; `Destroyed` 96
- `obj_type`: `11-Residential Buildings` 1,545; `995-Unclassified` 1,097; `12-Non-residential Buildings` 330
- `info`: `997-Not Applicable` 2,640; `1271-Non-residential farm buildings` 69; `1241-Communication buildings, stations, terminals and associated buildings` 64; `1251-Industrial buildings` 53; `123-Wholesale and retail trade buildings` 36; `1242-Garage buildings` 35; `1274-Other buildings not elsewhere classified` 23; `1252-Reservoirs, silos and warehouses` 15; `122-Office buildings` 15; `127-Other non-residential buildings` 6; `1263-School, university and research buildings` 5; `1211-Hotel buildings` 4; `1271` 3; `1272-Buildings used as places of worship and for religious activities` 2; `1222-Police station` 1; `1262-Museums and libraries` 1
- `dmg_src_name`: `GeoEye-1` 2,588; `WorldView-3` 384
- `or_src_name`: `Open Street Map` 2,309; `ESRI World Imagery` 473; `PlanetScope` 160; `WorldView-3` 30

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-built-up/emsr756-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR756](../README.md).
- AOI outlines: `aoi_number` joins [emsr756-analysis-extent](../emsr756-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR756' selects these rows.
