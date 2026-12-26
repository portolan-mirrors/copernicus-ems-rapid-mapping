# EMSR762 Flood in Emilia-Romagna, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR762](https://mapping.emergency.copernicus.eu/activations/EMSR762/), Flood in Emilia-Romagna, Italy (Flood, Italy): 2,584 features from 9 product package(s), AOI 01 Brisighella, 02 Idice, 03 Castel Bolognese, 04 Molinella, 06 Bagnacavallo, 07 Forli. Rows by `notation`: null on 1,215; Flooded area (788), Maximum flood extent (380), Flood trace (200), and 1 more values (1 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR762. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR762] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr762-observed-event.parquet` (GeoParquet), `emsr762-observed-event.pmtiles` (tiles, layer `emsr762-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,215), `observedEventA` (988), `maximumFloodExtentA` (380), `observedEventP` (1) |
| `product_type` | `DEL` (2,103), `GRA` (481) |
| `event_type` | `5-Flood` (1,369), `<null>` (1,215) |
| `obj_desc` | `Estimated Flood Depth` (1,215), `Riverine flood` (1,007), `Flash flood` (362) |
| `notation` | `<null>` (1,215), `Flooded area` (788), `Maximum flood extent` (380), `Flood trace` (200) |
| `det_method` | `Semi-automatic extraction` (2,103), `Photo-interpretation` (481) |
| `dmg_src_name` | `Not Applicable` (1,418), `Drone Imagery` (368), `COSMO-SkyMed Second Generation` (339), `RADARSAT-2` (237) |
| `value` | `<null>` (1,369), `Below 0.50` (740), `0.50 - 1.00` (290), `1.00 - 2.00` (141) |

## Provenance

From the EMS Rapid Mapping API record of EMSR762 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR762_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR762_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR762_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR762_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR762_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR762_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR762_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR762_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR762_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-observed-event/collection.json).
