# EMSR847 Tropical Cyclone Melissa in the Caribbean: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `modelledEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 33,898 features from 33 product package(s), AOI 01 Kingston, 13 Santiago de Cuba, 14 Guantanamo, 15 West Jamaica, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 37 Pondside. Rows by `notation`: null on 3,907; Flooded area (25,358), Flood trace (4,563), Not Applicable (70). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-observed-event.parquet` (GeoParquet), `emsr847-observed-event.pmtiles` (tiles, layer `emsr847-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `area`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (28,819), `floodDepthA` (3,907), `modelledEventA` (1,171), `observedEventP` (1) |
| `product_type` | `GRA` (27,572), `DEL` (6,326) |
| `event_type` | `5-Flood` (29,921), `<null>` (3,907), `6-Mass Movement` (70) |
| `obj_desc` | `Flash flood` (12,705), `Coastal flood` (12,021), `Riverine flood` (5,195), `Estimated Flood Depth` (3,907) |
| `notation` | `Flooded area` (25,358), `Flood trace` (4,563), `<null>` (3,907), `Not Applicable` (70) |
| `det_method` | `Semi-automatic extraction` (27,458), `Modelling` (5,078), `Photo-interpretation` (1,362) |
| `dmg_src_name` | `Legion` (9,842), `GeoEye-1` (7,654), `Not Applicable` (5,078), `Pleiades Neo` (3,557) |
| `value` | `<null>` (29,991), `Below 0.50` (1,780), `0.50 to 1.00` (961), `1.00 to 2.00` (870) |

## Provenance

From the EMS Rapid Mapping API record of EMSR847 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR847_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR847_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR847_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR847_AOI14_DEL_PRODUCT_v1.zip`: AOI 14, Delineation, first product, version 1
- `EMSR847_AOI15_DEL_PRODUCT_v2.zip`: AOI 15, Delineation, first product, version 2
- `EMSR847_AOI16_GRA_MONIT01_v1.zip`: AOI 16, Grading, monitoring 1, version 1
- `EMSR847_AOI16_GRA_MONIT02_v1.zip`: AOI 16, Grading, monitoring 2, version 1
- `EMSR847_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR847_AOI17_GRA_MONIT01_v2.zip`: AOI 17, Grading, monitoring 1, version 2
- `EMSR847_AOI17_GRA_MONIT02_v1.zip`: AOI 17, Grading, monitoring 2, version 1
- `EMSR847_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR847_AOI18_GRA_MONIT01_v1.zip`: AOI 18, Grading, monitoring 1, version 1
- `EMSR847_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR847_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR847_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR847_AOI20_GRA_MONIT01_v2.zip`: AOI 20, Grading, monitoring 1, version 2
- `EMSR847_AOI20_GRA_MONIT02_v1.zip`: AOI 20, Grading, monitoring 2, version 1
- `EMSR847_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR847_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR847_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR847_AOI24_GRA_MONIT01_v1.zip`: AOI 24, Grading, monitoring 1, version 1
- `EMSR847_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR847_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1
- `EMSR847_AOI26_GRA_MONIT01_v1.zip`: AOI 26, Grading, monitoring 1, version 1
- `EMSR847_AOI26_GRA_MONIT02_v1.zip`: AOI 26, Grading, monitoring 2, version 1
- `EMSR847_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1
- `EMSR847_AOI27_GRA_MONIT01_v1.zip`: AOI 27, Grading, monitoring 1, version 1
- `EMSR847_AOI27_GRA_PRODUCT_v2.zip`: AOI 27, Grading, first product, version 2
- `EMSR847_AOI28_GRA_PRODUCT_v2.zip`: AOI 28, Grading, first product, version 2
- `EMSR847_AOI29_GRA_MONIT01_v1.zip`: AOI 29, Grading, monitoring 1, version 1
- `EMSR847_AOI29_GRA_PRODUCT_v1.zip`: AOI 29, Grading, first product, version 1
- `EMSR847_AOI37_GRA_MONIT01_v1.zip`: AOI 37, Grading, monitoring 1, version 1
- `EMSR847_AOI37_GRA_PRODUCT_v1.zip`: AOI 37, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-observed-event/collection.json).
