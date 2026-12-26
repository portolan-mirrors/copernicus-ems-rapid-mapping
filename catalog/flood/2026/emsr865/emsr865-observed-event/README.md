# EMSR865 Flood in Cordoba, Colombia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR865](https://mapping.emergency.copernicus.eu/activations/EMSR865/), Flood in Cordoba, Colombia (Flood, Colombia): 90,758 features from 3 product package(s), AOI 01 Monterìa. Rows by `source_layer`: floodDepthA (49,786), modelledEventA (18,517), maximumFloodExtentA (11,506), and 1 more values (10,949 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR865. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR865] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr865-observed-event.parquet` (GeoParquet), `emsr865-observed-event.pmtiles` (tiles, layer `emsr865-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (49,786), `modelledEventA` (18,517), `maximumFloodExtentA` (11,506), `observedEventA` (10,949) |
| `product_type` | `DEL` (90,758) |
| `event_type` | `<null>` (49,786), `5-Flood` (40,972) |
| `obj_desc` | `Estimated Flood Depth` (49,786), `Riverine flood` (40,972) |
| `notation` | `<null>` (49,786), `Flooded area` (29,466), `Maximum flood extent` (11,506) |
| `det_method` | `Modelling` (79,809), `Semi-automatic extraction` (10,949) |
| `dmg_src_name` | `Not Applicable` (79,809), `Sentinel-1` (10,949) |
| `value` | `<null>` (40,972), `Below 0.50` (24,032), `0.50 to 1.00` (11,143), `1.00 to 2.00` (8,803) |

## Provenance

From the EMS Rapid Mapping API record of EMSR865 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR865_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR865_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR865_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr865/emsr865-observed-event/collection.json).
