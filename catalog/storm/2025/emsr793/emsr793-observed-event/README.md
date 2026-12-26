# EMSR793 Tropical Cyclone JUDE in Mozambique: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR793](https://mapping.emergency.copernicus.eu/activations/EMSR793/), Tropical Cyclone JUDE in Mozambique (Storm, Mozambique): 11,909 features from 4 product package(s), AOI 01 Monapo, 02 Mogincual. Rows by `source_layer`: floodDepthA (10,017), observedEventA (1,207), maximumFloodExtentA (685). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR793. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR793] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr793-observed-event.parquet` (GeoParquet), `emsr793-observed-event.pmtiles` (tiles, layer `emsr793-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (10,017), `observedEventA` (1,207), `maximumFloodExtentA` (685) |
| `product_type` | `DEL` (11,909) |
| `event_type` | `<null>` (10,017), `5-Flood` (1,892) |
| `obj_desc` | `Estimated Flood Depth` (10,017), `Riverine flood` (1,452), `Coastal flood` (440) |
| `notation` | `<null>` (10,017), `Flooded area` (1,207), `Maximum flood extent` (685) |
| `det_method` | `Semi-automatic extraction` (11,909) |
| `dmg_src_name` | `Not Applicable` (10,702), `COSMO-SkyMed Second Generation` (1,207) |
| `value` | `Below 0.50` (5,332), `0.50 - 1.00` (2,458), `<null>` (1,892), `1.00 - 2.00` (1,431) |

## Provenance

From the EMS Rapid Mapping API record of EMSR793 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR793_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR793_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR793_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR793_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr793/emsr793-observed-event/collection.json).
