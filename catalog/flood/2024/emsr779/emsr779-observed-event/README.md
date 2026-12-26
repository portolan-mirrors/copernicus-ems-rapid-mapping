# EMSR779 Flood in Cameroon: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR779](https://mapping.emergency.copernicus.eu/activations/EMSR779/), Flood in Cameroon (Flood, Cameroon): 27,908 features from 3 product package(s), AOI 01 Yagoua, 02 Makari, 03 Waza. Rows by `source_layer`: floodDepthA (20,164), observedEventA (7,744). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR779. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR779] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr779-observed-event.parquet` (GeoParquet), `emsr779-observed-event.pmtiles` (tiles, layer `emsr779-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (20,164), `observedEventA` (7,744) |
| `product_type` | `DEL` (27,908) |
| `event_type` | `<null>` (20,164), `5-Flood` (7,744) |
| `obj_desc` | `Estimated Flood Depth` (20,164), `Riverine flood` (7,744) |
| `notation` | `<null>` (20,164), `Flooded area` (7,744) |
| `det_method` | `Semi-automatic extraction` (27,908) |
| `dmg_src_name` | `Not Applicable` (20,164), `Sentinel-2` (7,744) |
| `value` | `Below 0.50` (11,020), `<null>` (7,744), `0.50 - 1.00` (4,195), `1.00 - 2.00` (2,143) |

## Provenance

From the EMS Rapid Mapping API record of EMSR779 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR779_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR779_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR779_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr779/emsr779-observed-event/collection.json).
