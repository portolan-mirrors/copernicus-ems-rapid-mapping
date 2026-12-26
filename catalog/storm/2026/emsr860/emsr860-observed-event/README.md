# EMSR860 Storm in Leinster Province, Ireland: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR860](https://mapping.emergency.copernicus.eu/activations/EMSR860/), Storm in Leinster Province, Ireland (Storm, Ireland): 33,089 features from 3 product package(s), AOI 02 County Kilkenny. Rows by `source_layer`: floodDepthA (19,393), modelledEventA (7,080), maximumFloodExtentA (4,569), and 1 more values (2,047 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR860. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR860] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr860-observed-event.parquet` (GeoParquet), `emsr860-observed-event.pmtiles` (tiles, layer `emsr860-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (19,393), `modelledEventA` (7,080), `maximumFloodExtentA` (4,569), `observedEventA` (2,047) |
| `product_type` | `DEL` (33,089) |
| `event_type` | `<null>` (19,393), `5-Flood` (13,696) |
| `obj_desc` | `Estimated Flood Depth` (19,393), `Riverine flood` (13,696) |
| `notation` | `<null>` (19,393), `Flooded area` (9,127), `Maximum flood extent` (4,569) |
| `det_method` | `Modelling` (26,752), `Semi-automatic extraction` (6,337) |
| `dmg_src_name` | `Not Applicable` (31,042), `Sentinel-1` (1,687), `TerraSAR-X` (360) |
| `value` | `<null>` (13,696), `Below 0.50` (8,947), `0.50 to 1.00` (4,559), `1.00 to 2.00` (3,350) |

## Provenance

From the EMS Rapid Mapping API record of EMSR860 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR860_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR860_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR860_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr860/emsr860-observed-event/collection.json).
