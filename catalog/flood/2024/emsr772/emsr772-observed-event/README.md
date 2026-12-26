# EMSR772 Flood in Cameroon: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR772](https://mapping.emergency.copernicus.eu/activations/EMSR772/), Flood in Cameroon (Flood, Cameroon): 34,884 features from 3 product package(s), AOI 01 Yagoua, 02 Makari, 03 Waza. Rows by `source_layer`: floodDepthA (19,650), observedEventA (15,234). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR772. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR772] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr772-observed-event.parquet` (GeoParquet), `emsr772-observed-event.pmtiles` (tiles, layer `emsr772-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (19,650), `observedEventA` (15,234) |
| `product_type` | `DEL` (34,884) |
| `event_type` | `<null>` (19,650), `5-Flood` (15,234) |
| `obj_desc` | `Estimated Flood Depth` (19,650), `Riverine flood` (15,234) |
| `notation` | `<null>` (19,650), `Flooded area` (15,186), `Flood trace` (48) |
| `det_method` | `Semi-automatic extraction` (34,836), `Photo-interpretation` (48) |
| `dmg_src_name` | `Not Applicable` (19,650), `Sentinel-2` (15,234) |
| `value` | `Below 0.50` (16,161), `<null>` (15,234), `0.50 - 1.00` (1,422), `2.00 - 4.00` (1,123) |

## Provenance

From the EMS Rapid Mapping API record of EMSR772 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR772_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR772_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR772_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr772/emsr772-observed-event/collection.json).
