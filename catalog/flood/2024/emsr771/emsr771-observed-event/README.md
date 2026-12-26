# EMSR771 Flood in Emilia- Romagna, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR771](https://mapping.emergency.copernicus.eu/activations/EMSR771/), Flood in Emilia- Romagna, Italy (Flood, Italy): 21,400 features from 15 product package(s), AOI 01 Budrio-Molinella, 04 Idice, 05 Cento, 06 Reggio Emilia, 07 Modena, 08 Colorno. Rows by `source_layer`: floodDepthA (14,656), maximumFloodExtentA (3,567), observedEventA (3,177). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR771. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR771] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr771-observed-event.parquet` (GeoParquet), `emsr771-observed-event.pmtiles` (tiles, layer `emsr771-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `AREA_M2`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_M2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (14,656), `maximumFloodExtentA` (3,567), `observedEventA` (3,177) |
| `product_type` | `DEL` (21,400) |
| `event_type` | `<null>` (14,656), `5-Flood` (6,744) |
| `obj_desc` | `Estimated Flood Depth` (14,656), `Riverine flood` (6,744) |
| `notation` | `<null>` (14,656), `Maximum flood extent` (3,567), `Flooded area` (3,177) |
| `det_method` | `Semi-automatic extraction` (21,400) |
| `dmg_src_name` | `Not Applicable` (18,223), `Sentinel-1` (1,162), `COSMO-SkyMed` (1,086), `COSMO-SkyMed Second Generation` (820) |
| `value` | `<null>` (6,744), `Below 0.50` (5,679), `0.50 - 1.00` (4,892), `1.00 - 2.00` (2,809) |

## Provenance

From the EMS Rapid Mapping API record of EMSR771 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR771_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR771_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR771_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR771_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR771_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR771_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR771_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR771_AOI06_DEL_MONIT02_v1.zip`: AOI 06, Delineation, monitoring 2, version 1
- `EMSR771_AOI06_DEL_MONIT03_v1.zip`: AOI 06, Delineation, monitoring 3, version 1
- `EMSR771_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR771_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR771_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR771_AOI08_DEL_MONIT02_v2.zip`: AOI 08, Delineation, monitoring 2, version 2
- `EMSR771_AOI08_DEL_MONIT03_v1.zip`: AOI 08, Delineation, monitoring 3, version 1
- `EMSR771_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr771/emsr771-observed-event/collection.json).
