# EMSR843 Flood in Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR843](https://mapping.emergency.copernicus.eu/activations/EMSR843/), Flood in Italy (Flood, Italy): 2,159 features from 3 product package(s), AOI 01 Seveso, 02 Blevio. Rows by `notation`: null on 1,072; Flooded area (611), Maximum flood extent (395), Flood trace (77), and 1 more values (4 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR843. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR843] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr843-observed-event.parquet` (GeoParquet), `emsr843-observed-event.pmtiles` (tiles, layer `emsr843-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,072), `modelledEventA` (471), `maximumFloodExtentA` (395), `observedEventA` (221) |
| `product_type` | `DEL` (2,155), `GRA` (4) |
| `event_type` | `5-Flood` (1,083), `<null>` (1,072), `6-Mass Movement` (4) |
| `obj_desc` | `Riverine flood` (1,083), `Estimated Flood Depth` (1,072), `Debris, Rockfall` (2), `Mudflow` (2) |
| `notation` | `<null>` (1,072), `Flooded area` (611), `Maximum flood extent` (395), `Flood trace` (77) |
| `det_method` | `Modelling` (1,938), `Semi-automatic extraction` (217), `Photo-interpretation` (4) |
| `dmg_src_name` | `Not Applicable` (1,938), `WorldView-2` (159), `SPOT-6-7` (58), `ESRI World Imagery` (4) |
| `value` | `<null>` (1,087), `Below 0.50` (785), `0.50 to 1.00` (201), `1.00 to 2.00` (67) |

## Provenance

From the EMS Rapid Mapping API record of EMSR843 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR843_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR843_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR843_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-observed-event/collection.json).
