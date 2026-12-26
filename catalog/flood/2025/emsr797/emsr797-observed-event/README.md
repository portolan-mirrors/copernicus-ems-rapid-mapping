# EMSR797 Flood in northern Bosnia-Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR797](https://mapping.emergency.copernicus.eu/activations/EMSR797/), Flood in northern Bosnia-Herzegovina (Flood, Bosnia and Herzegovina): 1,086 features from 6 product package(s), AOI 01 Kotor Varos, 02 Stanari, 03 Teslic. Rows by `source_layer`: floodDepthA (599), observedEventA (278), maximumFloodExtentA (209). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR797. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR797] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr797-observed-event.parquet` (GeoParquet), `emsr797-observed-event.pmtiles` (tiles, layer `emsr797-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (599), `observedEventA` (278), `maximumFloodExtentA` (209) |
| `product_type` | `DEL` (1,086) |
| `event_type` | `<null>` (599), `5-Flood` (487) |
| `obj_desc` | `Estimated Flood Depth` (599), `Riverine flood` (487) |
| `notation` | `<null>` (599), `Flooded area` (278), `Maximum flood extent` (209) |
| `det_method` | `Semi-automatic extraction` (1,086) |
| `dmg_src_name` | `Not Applicable` (808), `PAZ-1` (200), `COSMO-SkyMed` (78) |
| `value` | `<null>` (487), `Below 0.50` (320), `2.00 - 4.00` (126), `0.50 - 1.00` (76) |

## Provenance

From the EMS Rapid Mapping API record of EMSR797 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR797_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR797_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR797_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR797_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR797_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR797_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr797/emsr797-observed-event/collection.json).
