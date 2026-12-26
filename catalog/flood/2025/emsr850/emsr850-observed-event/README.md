# EMSR850 Flood in  Albania: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR850](https://mapping.emergency.copernicus.eu/activations/EMSR850/), Flood in  Albania (Flood, Albania): 6,687 features from 6 product package(s), AOI 02 Gjirokaster, 03 Mamurras, 05 Novosele, 06 Kune Vain Tale. Rows by `source_layer`: floodDepthA (3,801), observedEventA (1,610), modelledEventA (1,276). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR850. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR850] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr850-observed-event.parquet` (GeoParquet), `emsr850-observed-event.pmtiles` (tiles, layer `emsr850-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (3,801), `observedEventA` (1,610), `modelledEventA` (1,276) |
| `product_type` | `DEL` (6,449), `GRA` (238) |
| `event_type` | `<null>` (3,801), `5-Flood` (2,886) |
| `obj_desc` | `Estimated Flood Depth` (3,801), `Riverine flood` (2,886) |
| `notation` | `<null>` (3,801), `Flooded area` (2,698), `Flood trace` (188) |
| `det_method` | `Modelling` (5,077), `Semi-automatic extraction` (1,556), `Photo-interpretation` (54) |
| `dmg_src_name` | `Not Applicable` (5,077), `ICEYE` (1,159), `PlanetScope` (238), `Sentinel-1` (213) |
| `value` | `<null>` (2,886), `Below 0.50` (1,672), `1.00 to 2.00` (742), `0.50 to 1.00` (662) |

## Provenance

From the EMS Rapid Mapping API record of EMSR850 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR850_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR850_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR850_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR850_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR850_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR850_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-observed-event/collection.json).
