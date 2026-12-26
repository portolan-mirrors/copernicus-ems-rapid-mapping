# EMSR754 Flood in Viet Nam: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR754](https://mapping.emergency.copernicus.eu/activations/EMSR754/), Flood in Viet Nam (Flood, Viet Nam): 11,091 features from 11 product package(s), AOI 01 Co Tiet, 02 Nong Trang, 03 Hanoi, 04 Ha Long, 05 Hai Phong, 06 Thai Binh, 07 Nam Dinh, 08 Thanh Hoa, 09 Ninh Binh, 10 Hai Duong, 11 Chi Linh. Rows by `source_layer`: floodDepthA (8,945), observedEventA (2,146). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR754. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR754] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr754-observed-event.parquet` (GeoParquet), `emsr754-observed-event.pmtiles` (tiles, layer `emsr754-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `AREA_M2`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_M2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (8,945), `observedEventA` (2,146) |
| `product_type` | `DEL` (11,091) |
| `event_type` | `<null>` (8,945), `5-Flood` (2,146) |
| `obj_desc` | `Estimated Flood Depth` (8,945), `Riverine flood` (1,312), `Coastal flood` (834) |
| `notation` | `<null>` (8,945), `Flooded area` (1,868), `Flood trace` (278) |
| `det_method` | `Semi-automatic extraction` (11,043), `Photo-interpretation` (48) |
| `dmg_src_name` | `Not Applicable` (8,257), `WorldView-2` (1,091), `Pleiades-1A-1B` (961), `WorldView-3` (742) |
| `value` | `Below 0.50` (3,296), `<null>` (2,146), `2.00 - 4.00` (1,922), `1.00 - 2.00` (1,410) |

## Provenance

From the EMS Rapid Mapping API record of EMSR754 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR754_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR754_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR754_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR754_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR754_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR754_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR754_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR754_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR754_AOI09_DEL_PRODUCT_v2.zip`: AOI 09, Delineation, first product, version 2
- `EMSR754_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR754_AOI11_DEL_PRODUCT_v1.zip`: AOI 11, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr754/emsr754-observed-event/collection.json).
