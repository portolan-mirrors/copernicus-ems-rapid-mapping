# EMSR890 Wildfire in Diois, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR890](https://mapping.emergency.copernicus.eu/activations/EMSR890/), Wildfire in Diois, France (Wildfire, France): 714 features from 6 product package(s), AOI 01 Die. Rows by `notation`: Burnt area (608), Active Flames (87), Fire Fronts (19). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR890. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR890] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr890-observed-event.parquet` (GeoParquet), `emsr890-observed-event.pmtiles` (tiles, layer `emsr890-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (608), `observedEventP` (87), `observedEventL` (19) |
| `product_type` | `DEL` (466), `GRA` (241), `FEP` (7) |
| `event_type` | `8-Wildfire` (714) |
| `obj_desc` | `Forest Fire` (714) |
| `notation` | `Burnt area` (608), `Active Flames` (87), `Fire Fronts` (19) |
| `det_method` | `Semi-automatic extraction` (367), `Photo-interpretation` (347) |
| `dmg_src_name` | `Legion` (373), `Sentinel-2` (220), `GeoSat-2` (121) |

## Provenance

From the EMS Rapid Mapping API record of EMSR890 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR890_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR890_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR890_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR890_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR890_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR890_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-observed-event/collection.json).
