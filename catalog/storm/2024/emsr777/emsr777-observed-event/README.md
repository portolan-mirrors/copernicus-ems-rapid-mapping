# EMSR777 Tropical Storm Sara in Belize: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR777](https://mapping.emergency.copernicus.eu/activations/EMSR777/), Tropical Storm Sara in Belize (Storm, Belize): 8,043 features from 7 product package(s), AOI 01 Belize City, 02 San Ignacio, 03 Benque, 04 Maskall, 05 Crooked Tree. Rows by `source_layer`: floodDepthA (5,659), observedEventA (2,384). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR777. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR777] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr777-observed-event.parquet` (GeoParquet), `emsr777-observed-event.pmtiles` (tiles, layer `emsr777-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (5,659), `observedEventA` (2,384) |
| `product_type` | `DEL` (7,695), `GRA` (348) |
| `event_type` | `<null>` (5,659), `5-Flood` (2,384) |
| `obj_desc` | `Estimated Flood Depth` (5,659), `Riverine flood` (1,774), `Flash flood` (610) |
| `notation` | `<null>` (5,659), `Flooded area` (2,208), `Flood trace` (176) |
| `det_method` | `Semi-automatic extraction` (7,695), `Photo-interpretation` (348) |
| `dmg_src_name` | `Not Applicable` (5,659), `Sentinel-1` (1,646), `WorldView-2` (262), `WorldView-3` (197) |
| `value` | `Below 0.50` (2,696), `<null>` (2,384), `0.50 - 1.00` (1,351), `1.00 - 2.00` (925) |

## Provenance

From the EMS Rapid Mapping API record of EMSR777 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR777_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR777_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR777_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR777_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR777_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR777_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR777_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-observed-event/collection.json).
