# EMSR764 Flood in Lower Austria, Austria: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR764](https://mapping.emergency.copernicus.eu/activations/EMSR764/), Flood in Lower Austria, Austria (Flood, Austria): 909 features from 5 product package(s), AOI 01 Mank, 02 Lilienfeld, 03 Gaming, 04 Frankenfels. Rows by `notation`: Flood trace (730), Not Applicable (96), Flooded area (83). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR764. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR764] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr764-observed-event.parquet` (GeoParquet), `emsr764-observed-event.pmtiles` (tiles, layer `emsr764-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (909) |
| `product_type` | `GRA` (909) |
| `event_type` | `5-Flood` (813), `6-Mass Movement` (96) |
| `obj_desc` | `Riverine flood` (813), `Landslide` (96) |
| `notation` | `Flood trace` (730), `Not Applicable` (96), `Flooded area` (83) |
| `det_method` | `Photo-interpretation` (909) |
| `dmg_src_name` | `WorldView-3` (888), `Pleiades-1A-1B` (21) |

## Provenance

From the EMS Rapid Mapping API record of EMSR764 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR764_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR764_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR764_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR764_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR764_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-observed-event/collection.json).
