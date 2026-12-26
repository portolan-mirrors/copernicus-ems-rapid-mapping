# EMSR770 Flood in Bosnia and Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR770](https://mapping.emergency.copernicus.eu/activations/EMSR770/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 376 features from 6 product package(s), AOI 01 Konjic, 02 Jablanica, 03 Bakovici. Rows by `notation`: Not Applicable (268), Flood trace (96), Erosion (9), and 1 more values (3 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR770. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR770] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr770-observed-event.parquet` (GeoParquet), `emsr770-observed-event.pmtiles` (tiles, layer `emsr770-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (376) |
| `product_type` | `GRA` (366), `DEL` (10) |
| `event_type` | `6-Mass Movement` (268), `5-Flood` (108) |
| `obj_desc` | `Landslide` (135), `Riverine flood` (108), `Mudflow` (67), `Debris, Rockfall` (66) |
| `notation` | `Not Applicable` (268), `Flood trace` (96), `Erosion` (9), `Flooded area` (3) |
| `det_method` | `Photo-interpretation` (363), `Semi-automatic extraction` (13) |
| `dmg_src_name` | `Pleiades-1A-1B` (313), `SPOT-6-7` (63) |

## Provenance

From the EMS Rapid Mapping API record of EMSR770 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR770_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR770_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR770_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR770_AOI02_GRA_MONIT02_v2.zip`: AOI 02, Grading, monitoring 2, version 2
- `EMSR770_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR770_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-observed-event/collection.json).
