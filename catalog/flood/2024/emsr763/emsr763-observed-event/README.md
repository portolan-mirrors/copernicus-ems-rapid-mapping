# EMSR763 Flood in Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR763](https://mapping.emergency.copernicus.eu/activations/EMSR763/), Flood in Germany (Flood, Germany): 25,329 features from 8 product package(s), AOI 01 BRANDENBURG. Rows by `source_layer`: floodDepthA (20,889), observedEventA (2,575), maximumFloodExtentA (1,865). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR763. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR763] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr763-observed-event.parquet` (GeoParquet), `emsr763-observed-event.pmtiles` (tiles, layer `emsr763-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (20,889), `observedEventA` (2,575), `maximumFloodExtentA` (1,865) |
| `product_type` | `DEL` (25,329) |
| `event_type` | `<null>` (20,889), `5-Flood` (4,440) |
| `obj_desc` | `Estimated Flood Depth` (20,889), `Riverine flood` (4,440) |
| `notation` | `<null>` (20,889), `Flooded area` (2,575), `Maximum flood extent` (1,865) |
| `det_method` | `Semi-automatic extraction` (25,329) |
| `dmg_src_name` | `Not Applicable` (22,754), `PAZ-1` (1,308), `Sentinel-1` (626), `COSMO-SkyMed Second Generation` (481) |
| `value` | `2.00 - 4.00` (8,533), `<null>` (4,440), `0.50 - 1.00` (4,390), `Below 0.50` (4,218) |

## Provenance

From the EMS Rapid Mapping API record of EMSR763 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR763_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR763_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR763_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR763_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR763_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR763_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR763_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR763_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr763/emsr763-observed-event/collection.json).
