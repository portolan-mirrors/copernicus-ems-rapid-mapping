# EMSR867 Tropical Cyclone GEZANI-26 in Madagascar: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR867](https://mapping.emergency.copernicus.eu/activations/EMSR867/), Tropical Cyclone GEZANI-26 in Madagascar (Storm, Madagascar): 4,817 features from 8 product package(s), AOI 01 Toamasina, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West. Rows by `notation`: Flooded area (4,510), Flood trace (307). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR867. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR867] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr867-observed-event.parquet` (GeoParquet), `emsr867-observed-event.pmtiles` (tiles, layer `emsr867-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (4,817) |
| `product_type` | `GRA` (4,817) |
| `event_type` | `5-Flood` (4,817) |
| `obj_desc` | `Riverine flood` (4,817) |
| `notation` | `Flooded area` (4,510), `Flood trace` (307) |
| `det_method` | `Semi-automatic extraction` (3,902), `Photo-interpretation` (915) |
| `dmg_src_name` | `Pleiades-1A-1B` (3,482), `WorldView-3` (750), `Legion` (585) |

## Provenance

From the EMS Rapid Mapping API record of EMSR867 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR867_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR867_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR867_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR867_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR867_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR867_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR867_AOI08_GRA_MONIT01_v1.zip`: AOI 08, Grading, monitoring 1, version 1
- `EMSR867_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-observed-event/collection.json).
