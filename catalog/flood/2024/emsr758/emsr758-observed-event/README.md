# EMSR758 Flood in Galati and Vaslui counties, Romania: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR758](https://mapping.emergency.copernicus.eu/activations/EMSR758/), Flood in Galati and Vaslui counties, Romania (Flood, Romania): 1,267 features from 3 product package(s), AOI 03 Pechea. Rows by `notation`: null on 611; Flooded area (476), Maximum flood extent (180). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR758. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR758] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr758-observed-event.parquet` (GeoParquet), `emsr758-observed-event.pmtiles` (tiles, layer `emsr758-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (611), `observedEventA` (476), `maximumFloodExtentA` (180) |
| `product_type` | `DEL` (1,159), `FEP` (108) |
| `event_type` | `5-Flood` (656), `<null>` (611) |
| `obj_desc` | `Estimated Flood Depth` (611), `Flash flood` (417), `Riverine flood` (239) |
| `notation` | `<null>` (611), `Flooded area` (476), `Maximum flood extent` (180) |
| `det_method` | `Semi-automatic extraction` (1,267) |
| `dmg_src_name` | `Not Applicable` (791), `COSMO-SkyMed Second Generation` (237), `PAZ-1` (131), `Sentinel-1` (108) |
| `value` | `<null>` (656), `Below 0.50` (449), `0.50 - 1.00` (118), `1.00 - 2.00` (41) |

## Provenance

From the EMS Rapid Mapping API record of EMSR758 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR758_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR758_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR758_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr758/emsr758-observed-event/collection.json).
