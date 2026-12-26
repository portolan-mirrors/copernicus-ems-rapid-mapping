# EMSR759 Flood on the Danube in Hungary, Austria, and Slovakia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR759](https://mapping.emergency.copernicus.eu/activations/EMSR759/), Flood on the Danube in Hungary, Austria, and Slovakia (Flood, Hungary, Austria, Slovakia): 8,775 features from 4 product package(s), AOI 01 Esztergom, 02 Komarno. Rows by `source_layer`: floodDepthA (7,191), observedEventA (952), maximumFloodExtentA (632). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR759. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR759] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr759-observed-event.parquet` (GeoParquet), `emsr759-observed-event.pmtiles` (tiles, layer `emsr759-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (7,191), `observedEventA` (952), `maximumFloodExtentA` (632) |
| `product_type` | `DEL` (8,775) |
| `event_type` | `<null>` (7,191), `5-Flood` (1,584) |
| `obj_desc` | `Estimated Flood Depth` (7,191), `Riverine flood` (1,584) |
| `notation` | `<null>` (7,191), `Flooded area` (841), `Maximum flood extent` (632), `Flood trace` (111) |
| `det_method` | `Semi-automatic extraction` (8,666), `Photo-interpretation` (109) |
| `dmg_src_name` | `Not Applicable` (7,367), `GeoEye-1` (746), `Sentinel-1` (420), `<null>` (242) |
| `value` | `4.00 - 6.00` (2,126), `Below 0.50` (1,812), `0.50 - 1.00` (1,629), `<null>` (1,584) |

## Provenance

From the EMS Rapid Mapping API record of EMSR759 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR759_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR759_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR759_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR759_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr759/emsr759-observed-event/collection.json).
