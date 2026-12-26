# EMSR892 Wildfire in Andalusia, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR892](https://mapping.emergency.copernicus.eu/activations/EMSR892/), Wildfire in Andalusia, Spain (Wildfire, Spain): 3,218 features from 3 product package(s), AOI 01 Los Gallardos. Rows by `notation`: Burnt area (3,150), Active Flames (34), Fire Fronts (19), and 1 more values (15 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR892. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR892] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr892-observed-event.parquet` (GeoParquet), `emsr892-observed-event.pmtiles` (tiles, layer `emsr892-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (3,150), `observedEventP` (34), `observedEventL` (19), `previousObservedEventA` (15) |
| `product_type` | `GRA` (1,800), `DEL` (1,418) |
| `event_type` | `8-Wildfire` (3,218) |
| `obj_desc` | `Forest Fire` (3,218) |
| `notation` | `Burnt area` (3,150), `Active Flames` (34), `Fire Fronts` (19), `Previous burnt area` (15) |
| `det_method` | `Semi-automatic extraction` (3,165), `Photo-interpretation` (53) |
| `dmg_src_name` | `Legion` (1,799), `WorldView-3` (1,351), `Sentinel-2` (66), `ESRI World Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR892 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR892_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR892_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR892_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-observed-event/collection.json).
