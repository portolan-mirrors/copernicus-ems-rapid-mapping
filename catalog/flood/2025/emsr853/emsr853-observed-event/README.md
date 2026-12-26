# EMSR853 Flood in  Bolivia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR853](https://mapping.emergency.copernicus.eu/activations/EMSR853/), Flood in  Bolivia (Flood, Bolivia): 5,111 features from 10 product package(s), AOI 01 Portachuelo, 02 Santa Rosa del Sara, 04 El Torno, 06 Montero, 07 Warnes, 08 La Caranda. Rows by `notation`: null on 2,059; Flooded area (1,850), Flood trace (802), Maximum flood extent (352), and 1 more values (48 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR853. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR853] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr853-observed-event.parquet` (GeoParquet), `emsr853-observed-event.pmtiles` (tiles, layer `emsr853-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (2,059), `observedEventA` (1,547), `modelledEventA` (1,153), `maximumFloodExtentA` (352) |
| `product_type` | `DEL` (4,229), `GRA` (882) |
| `event_type` | `5-Flood` (3,004), `<null>` (2,059), `6-Mass Movement` (48) |
| `obj_desc` | `Riverine flood` (2,467), `Estimated Flood Depth` (2,059), `Flash flood` (537), `Landslide` (48) |
| `notation` | `<null>` (2,059), `Flooded area` (1,850), `Flood trace` (802), `Maximum flood extent` (352) |
| `det_method` | `Modelling` (3,564), `Photo-interpretation` (877), `Semi-automatic extraction` (670) |
| `dmg_src_name` | `Not Applicable` (3,564), `WorldView-3` (537), `COSMO-SkyMed` (315), `Legion` (310) |
| `value` | `<null>` (3,052), `Below 0.50` (1,440), `0.50 to 1.00` (444), `1.00 to 2.00` (139) |

## Provenance

From the EMS Rapid Mapping API record of EMSR853 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR853_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR853_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR853_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR853_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR853_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR853_AOI06_GRA_MONIT01_v1.zip`: AOI 06, Grading, monitoring 1, version 1
- `EMSR853_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR853_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR853_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR853_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-observed-event/collection.json).
