# EMSR915 Wildfire in Mallakaster municipality, Albania: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR915](https://mapping.emergency.copernicus.eu/activations/EMSR915/), Wildfire in Mallakaster municipality, Albania (Wildfire, Albania): 943 features from 6 product package(s), AOI 01 Riban. Rows by `notation`: Burnt area (898), Previous burnt area (25), Active Flames (18), and 1 more values (2 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR915. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR915] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr915-observed-event.parquet` (GeoParquet), `emsr915-observed-event.pmtiles` (tiles, layer `emsr915-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (898), `previousObservedEventA` (25), `observedEventP` (18), `observedEventL` (2) |
| `product_type` | `DEL` (925), `FEP` (18) |
| `event_type` | `8-Wildfire` (943) |
| `obj_desc` | `Forest Fire` (943) |
| `notation` | `Burnt area` (898), `Previous burnt area` (25), `Active Flames` (18), `Fire Fronts` (2) |
| `det_method` | `Semi-automatic extraction` (931), `Photo-interpretation` (12) |
| `dmg_src_name` | `Legion` (520), `SPOT-6-7` (305), `Sentinel-2` (62), `GeoSat-2` (38) |

## Provenance

From the EMS Rapid Mapping API record of EMSR915 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR915_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR915_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR915_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR915_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR915_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR915_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr915/emsr915-observed-event/collection.json).
