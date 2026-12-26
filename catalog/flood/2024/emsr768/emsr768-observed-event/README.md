# EMSR768 Flood in Croatia and Slovenia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR768](https://mapping.emergency.copernicus.eu/activations/EMSR768/), Flood in Croatia and Slovenia (Flood, Slovenia, Croatia): 5,366 features from 7 product package(s), AOI 01 Petrinja, 02 Karlovac. Rows by `source_layer`: floodDepthA (2,754), maximumFloodExtentA (1,615), observedEventA (997). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR768. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR768] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr768-observed-event.parquet` (GeoParquet), `emsr768-observed-event.pmtiles` (tiles, layer `emsr768-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (2,754), `maximumFloodExtentA` (1,615), `observedEventA` (997) |
| `product_type` | `DEL` (5,366) |
| `event_type` | `<null>` (2,754), `5-Flood` (2,612) |
| `obj_desc` | `Estimated Flood Depth` (2,754), `Riverine flood` (2,612) |
| `notation` | `<null>` (2,754), `Maximum flood extent` (1,615), `Flooded area` (997) |
| `det_method` | `Semi-automatic extraction` (5,366) |
| `dmg_src_name` | `Not Applicable` (4,369), `COSMO-SkyMed` (534), `COSMO-SkyMed Second Generation` (391), `Sentinel-1` (72) |
| `value` | `<null>` (2,612), `Below 0.50` (1,440), `0.50 - 1.00` (510), `1.00 - 2.00` (505) |

## Provenance

From the EMS Rapid Mapping API record of EMSR768 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR768_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR768_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR768_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR768_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR768_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR768_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR768_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr768/emsr768-observed-event/collection.json).
