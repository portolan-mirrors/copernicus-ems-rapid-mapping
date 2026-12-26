# EMSR783 Flood in Scotland, United Kingdom: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR783](https://mapping.emergency.copernicus.eu/activations/EMSR783/), Flood in Scotland, United Kingdom (Flood, United Kingdom): 3,303 features from 5 product package(s), AOI 01 Aviemore, 03 Crieff, 04 Aberfoyle. Rows by `source_layer`: floodDepthA (2,267), observedEventA (626), maximumFloodExtentA (410). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR783. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR783] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr783-observed-event.parquet` (GeoParquet), `emsr783-observed-event.pmtiles` (tiles, layer `emsr783-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (2,267), `observedEventA` (626), `maximumFloodExtentA` (410) |
| `product_type` | `DEL` (3,303) |
| `event_type` | `<null>` (2,267), `5-Flood` (1,036) |
| `obj_desc` | `Estimated Flood Depth` (2,267), `Riverine flood` (1,036) |
| `notation` | `<null>` (2,267), `Flooded area` (626), `Maximum flood extent` (410) |
| `det_method` | `Semi-automatic extraction` (3,303) |
| `dmg_src_name` | `Not Applicable` (2,677), `Sentinel-1` (347), `RCM` (173), `PAZ-1` (106) |
| `value` | `<null>` (1,036), `Below 0.50` (978), `1.00 - 2.00` (459), `0.50 - 1.00` (458) |

## Provenance

From the EMS Rapid Mapping API record of EMSR783 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR783_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR783_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR783_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR783_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR783_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr783/emsr783-observed-event/collection.json).
