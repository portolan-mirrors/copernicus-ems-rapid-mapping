# EMSR917 Wildfire in Lura National Park, Albania: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR917](https://mapping.emergency.copernicus.eu/activations/EMSR917/), Wildfire in Lura National Park, Albania (Wildfire, Albania): 989 features from 9 product package(s), AOI 01 Lura National Park, 02 Kruje. Rows by `notation`: Burnt area (841), Previous burnt area (90), Active Flames (56), and 1 more values (2 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR917. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR917] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr917-observed-event.parquet` (GeoParquet), `emsr917-observed-event.pmtiles` (tiles, layer `emsr917-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (841), `previousObservedEventA` (90), `observedEventP` (56), `observedEventL` (2) |
| `product_type` | `DEL` (740), `GRA` (249) |
| `event_type` | `8-Wildfire` (989) |
| `obj_desc` | `Forest Fire` (740), `Land fire: Brush, bush, Pasture` (249) |
| `notation` | `Burnt area` (841), `Previous burnt area` (90), `Active Flames` (56), `Fire Fronts` (2) |
| `det_method` | `Semi-automatic extraction` (945), `Photo-interpretation` (44) |
| `dmg_src_name` | `Legion` (696), `SPOT-6-7` (177), `Pleiades-1A-1B` (90), `Sentinel-2` (26) |

## Provenance

From the EMS Rapid Mapping API record of EMSR917 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR917_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR917_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR917_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR917_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR917_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR917_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR917_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR917_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR917_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-observed-event/collection.json).
