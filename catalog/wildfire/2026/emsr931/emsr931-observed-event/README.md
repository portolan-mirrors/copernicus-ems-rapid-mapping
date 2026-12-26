# EMSR931 Wildfire in Island of Brac, Croatia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR931](https://mapping.emergency.copernicus.eu/activations/EMSR931/), Wildfire in Island of Brac, Croatia (Wildfire, Croatia): 1,177 features from 3 product package(s), AOI 01 Podhume. Rows by `notation`: Burnt area (1,086), Active Flames (75), Fire Fronts (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR931. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR931] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr931-observed-event.parquet` (GeoParquet), `emsr931-observed-event.pmtiles` (tiles, layer `emsr931-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,086), `observedEventP` (75), `observedEventL` (16) |
| `product_type` | `DEL` (747), `GRA` (430) |
| `event_type` | `8-Wildfire` (1,177) |
| `obj_desc` | `Forest Fire` (1,177) |
| `notation` | `Burnt area` (1,086), `Active Flames` (75), `Fire Fronts` (16) |
| `det_method` | `Semi-automatic extraction` (1,085), `Photo-interpretation` (92) |
| `dmg_src_name` | `Legion` (739), `WorldView-3` (429), `Sentinel-2` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR931 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR931_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR931_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR931_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-observed-event/collection.json).
