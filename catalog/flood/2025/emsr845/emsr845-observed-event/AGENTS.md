# emsr845-observed-event: agent guide

EMSR845, Flood in Mexico (Mexico), activated 2025-10-13. AOIs: 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa, 06 Alamo Tuxpan.

Layers `floodDepthA`, `observedEventA`, `modelledEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR845_AOI02_GRA_PRODUCT_v1.zip`, `EMSR845_AOI03_GRA_PRODUCT_v1.zip`, `EMSR845_AOI05_GRA_PRODUCT_v1.zip`, `EMSR845_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 3,694; `observedEventA` 1,068; `modelledEventA` 870
- `product_type`: `DEL` 5,079; `GRA` 553
- `event_type`: `<null>` 3,694; `5-Flood` 1,878; `6-Mass Movement` 60
- `obj_desc`: `Estimated Flood Depth` 3,694; `Riverine flood` 1,597; `Flash flood` 281; `Landslide` 60
- `notation`: `<null>` 3,694; `Flooded area` 1,721; `Flood trace` 157; `Not Applicable` 60
- `det_method`: `Modelling` 4,564; `Semi-automatic extraction` 654; `Photo-interpretation` 414
- `dmg_src_name`: `Not Applicable` 4,564; `Sentinel-1` 515; `Legion` 383; `GeoEye-1` 170
- `value`: `<null>` 1,938; `Below 0.50` 1,239; `Above 4.00` 1,068; `0.50 to 1.00` 536; `1.00 to 2.00` 472; `2.00 to 4.00` 379

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-observed-event/emsr845-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR845](../README.md).
- AOI outlines: `aoi_number` joins [emsr845-analysis-extent](../emsr845-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR845' selects these rows.
