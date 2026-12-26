# EMSR830 Wildfire in Campania, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`previousObservedEventA`, `observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR830](https://mapping.emergency.copernicus.eu/activations/EMSR830/), Wildfire in Campania, Italy (Wildfire, Italy): 1,327 features from 5 product package(s), AOI 01 Terzigno. Rows by `notation`: Previous burnt area (777), Burnt area (464), Active Flames (74), and 1 more values (12 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR830. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR830] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr830-observed-event.parquet` (GeoParquet), `emsr830-observed-event.pmtiles` (tiles, layer `emsr830-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `previousObservedEventA` (777), `observedEventA` (464), `observedEventP` (74), `observedEventL` (12) |
| `product_type` | `GRA` (723), `DEL` (554), `FEP` (50) |
| `event_type` | `8-Wildfire` (1,327) |
| `obj_desc` | `Forest Fire` (1,327) |
| `notation` | `Previous burnt area` (777), `Burnt area` (464), `Active Flames` (74), `Fire Fronts` (12) |
| `det_method` | `Semi-automatic extraction` (1,241), `Photo-interpretation` (86) |
| `dmg_src_name` | `ESRI World Imagery` (777), `WorldView-3` (144), `Legion` (132), `WorldView-2` (125) |

## Provenance

From the EMS Rapid Mapping API record of EMSR830 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR830_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR830_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR830_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR830_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR830_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-observed-event/collection.json).
