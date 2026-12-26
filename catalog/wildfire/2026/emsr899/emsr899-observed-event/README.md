# EMSR899 Wildfire in Saumos, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR899](https://mapping.emergency.copernicus.eu/activations/EMSR899/), Wildfire in Saumos, France (Wildfire, France): 20,673 features from 5 product package(s), AOI 01 Le Porge. Rows by `notation`: Burnt area (20,083), Active Flames (471), Fire Fronts (119). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR899. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR899] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr899-observed-event.parquet` (GeoParquet), `emsr899-observed-event.pmtiles` (tiles, layer `emsr899-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (20,083), `observedEventP` (471), `observedEventL` (119) |
| `product_type` | `GRA` (13,239), `DEL` (7,434) |
| `event_type` | `8-Wildfire` (20,673) |
| `obj_desc` | `Forest Fire` (12,579), `Land fire: Brush, bush, Pasture` (8,094) |
| `notation` | `Burnt area` (20,083), `Active Flames` (471), `Fire Fronts` (119) |
| `det_method` | `Semi-automatic extraction` (20,083), `Photo-interpretation` (590) |
| `dmg_src_name` | `Legion` (18,204), `Sentinel-2` (2,469) |

## Provenance

From the EMS Rapid Mapping API record of EMSR899 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR899_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR899_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR899_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR899_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR899_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-observed-event/collection.json).
