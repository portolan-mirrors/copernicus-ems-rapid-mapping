# EMSR781 Tropical Cyclone CHIDO in Mozambique: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR781](https://mapping.emergency.copernicus.eu/activations/EMSR781/), Tropical Cyclone CHIDO in Mozambique (Storm, Mozambique): 5,515 features from 3 product package(s), AOI 01 Pemba, 05 Mecufi, 08 Lurio. Rows by `source_layer`: floodDepthA (3,463), observedEventA (2,052). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR781. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR781] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr781-observed-event.parquet` (GeoParquet), `emsr781-observed-event.pmtiles` (tiles, layer `emsr781-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (3,463), `observedEventA` (2,052) |
| `product_type` | `DEL` (5,440), `GRA` (75) |
| `event_type` | `<null>` (3,463), `5-Flood` (2,052) |
| `obj_desc` | `Estimated Flood Depth` (3,463), `Coastal flood` (1,977), `Flash flood` (75) |
| `notation` | `<null>` (3,463), `Flooded area` (2,000), `Flood trace` (52) |
| `det_method` | `Semi-automatic extraction` (5,440), `Photo-interpretation` (75) |
| `dmg_src_name` | `Not Applicable` (3,463), `RADARSAT-2` (1,977), `Pleiades Neo` (57), `Pleiades-1A-1B` (17) |
| `value` | `<null>` (2,052), `Below 0.50` (1,679), `0.50 - 1.00` (547), `2.00 - 4.00` (470) |

## Provenance

From the EMS Rapid Mapping API record of EMSR781 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR781_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR781_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR781_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-observed-event/collection.json).
