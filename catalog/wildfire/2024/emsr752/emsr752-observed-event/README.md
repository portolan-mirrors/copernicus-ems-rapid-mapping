# EMSR752 Wildfires in Saxony-Anhalt, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR752](https://mapping.emergency.copernicus.eu/activations/EMSR752/), Wildfires in Saxony-Anhalt, Germany (Wildfire, Germany): 17 features from 4 product package(s), AOI 01 Wernigerode, 02 Oranienbaum. Rows by `notation`: Burnt area (10), Active Flames (6), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR752. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR752] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr752-observed-event.parquet` (GeoParquet), `emsr752-observed-event.pmtiles` (tiles, layer `emsr752-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (10), `observedEventP` (6), `observedEventL` (1) |
| `product_type` | `FEP` (11), `GRA` (6) |
| `event_type` | `8-Wildfire` (17) |
| `obj_desc` | `Forest Fire` (17) |
| `notation` | `Burnt area` (10), `Active Flames` (6), `Fire Fronts` (1) |
| `det_method` | `Photo-interpretation` (15), `Semi-automatic extraction` (2) |
| `dmg_src_name` | `Sentinel-2` (11), `WorldView-2` (5), `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR752 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR752_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR752_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR752_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR752_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-observed-event/collection.json).
