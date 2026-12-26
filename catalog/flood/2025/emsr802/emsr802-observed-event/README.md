# EMSR802 Flood in Romania: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR802](https://mapping.emergency.copernicus.eu/activations/EMSR802/), Flood in Romania (Flood, Romania): 847 features from 3 product package(s), AOI 01 Ghimbav, 02 Lunca Marcusului, 03 Borosneu Mare. Rows by `source_layer`: floodDepthA (563), observedEventA (284). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR802. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR802] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr802-observed-event.parquet` (GeoParquet), `emsr802-observed-event.pmtiles` (tiles, layer `emsr802-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (563), `observedEventA` (284) |
| `product_type` | `DEL` (847) |
| `event_type` | `<null>` (563), `5-Flood` (284) |
| `obj_desc` | `Estimated Flood Depth` (563), `Riverine flood` (284) |
| `notation` | `<null>` (563), `Flooded area` (284) |
| `det_method` | `Semi-automatic extraction` (847) |
| `dmg_src_name` | `Not Applicable` (563), `Sentinel-1` (284) |
| `value` | `Below 0.50` (351), `<null>` (284), `0.50 - 1.00` (104), `2.00 - 4.00` (81) |

## Provenance

From the EMS Rapid Mapping API record of EMSR802 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR802_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR802_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR802_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr802/emsr802-observed-event/collection.json).
