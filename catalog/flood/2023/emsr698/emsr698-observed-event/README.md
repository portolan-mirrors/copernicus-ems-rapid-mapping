# EMSR698 Flood in Scotland, United Kingdom: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR698](https://mapping.emergency.copernicus.eu/activations/EMSR698/), Flood in Scotland, United Kingdom (Flood, United Kingdom): 33,426 features from 5 product package(s), AOI 01 River Spey, 02 River Tay, 03 Kelvin-Teith. Rows by `source_layer`: waterDepthA (30,898), waterExtentA (1,251), observedEventA (648), and 1 more values (629 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR698. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR698] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr698-observed-event.parquet` (GeoParquet), `emsr698-observed-event.pmtiles` (tiles, layer `emsr698-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (30,898), `waterExtentA` (1,251), `observedEventA` (648), `maximumWaterExtentA` (629) |
| `product_type` | `DEL` (33,426) |
| `event_type` | `<null>` (32,778), `5-Flood` (648) |
| `obj_desc` | `Water Depth` (30,898), `Water Extent` (1,251), `Maximum Water Extent` (629), `Riverine flood` (525) |
| `notation` | `<null>` (30,898), `Not Applicable` (1,880), `Flooded area` (648) |
| `det_method` | `Semi-automatic extraction` (33,426) |
| `dmg_src_name` | `Not Applicable` (32,778), `Sentinel-1` (648) |
| `value` | `0.50 - 1.00` (10,567), `0.15 - 0.50` (9,996), `1.00 - 2.00` (7,618), `<null>` (2,528) |

## Provenance

From the EMS Rapid Mapping API record of EMSR698 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR698_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR698_AOI01_DEL_PRODUCT_v5.zip`: AOI 01, Delineation, first product, version 5
- `EMSR698_AOI02_DEL_MONIT01_v4.zip`: AOI 02, Delineation, monitoring 1, version 4
- `EMSR698_AOI02_DEL_PRODUCT_v3.zip`: AOI 02, Delineation, first product, version 3
- `EMSR698_AOI03_DEL_PRODUCT_v3.zip`: AOI 03, Delineation, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr698/emsr698-observed-event/collection.json).
