# EMSR855 Flood in  Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR855](https://mapping.emergency.copernicus.eu/activations/EMSR855/), Flood in  Italy (Flood, Italy): 10,527 features from 2 product package(s), AOI 01 Aniene River. Rows by `source_layer`: floodDepthA (8,185), modelledEventA (1,337), maximumFloodExtentA (875), and 1 more values (130 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR855. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR855] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr855-observed-event.parquet` (GeoParquet), `emsr855-observed-event.pmtiles` (tiles, layer `emsr855-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (8,185), `modelledEventA` (1,337), `maximumFloodExtentA` (875), `observedEventA` (130) |
| `product_type` | `DEL` (10,527) |
| `event_type` | `<null>` (8,185), `5-Flood` (2,342) |
| `obj_desc` | `Estimated Flood Depth` (8,185), `Riverine flood` (2,342) |
| `notation` | `<null>` (8,185), `Flooded area` (1,467), `Maximum flood extent` (875) |
| `det_method` | `Modelling` (10,397), `Semi-automatic extraction` (130) |
| `dmg_src_name` | `Not Applicable` (10,397), `Sentinel-1` (130) |
| `value` | `Below 0.50` (2,968), `<null>` (2,342), `2.00 to 4.00` (1,837), `1.00 to 2.00` (1,308) |

## Provenance

From the EMS Rapid Mapping API record of EMSR855 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR855_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR855_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr855/emsr855-observed-event/collection.json).
