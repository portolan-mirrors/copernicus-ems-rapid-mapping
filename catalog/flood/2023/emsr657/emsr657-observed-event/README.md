# EMSR657 Flood in Daugava River valley, Latvia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR657](https://mapping.emergency.copernicus.eu/activations/EMSR657/), Flood in Daugava River valley, Latvia (Flood, Latvia): 1,881 features from 7 product package(s), AOI 01 DaugavaRiver. Rows by `notation`: Flooded area (989), Previous flooded area (892). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR657. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR657] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr657-observed-event.parquet` (GeoParquet), `emsr657-observed-event.pmtiles` (tiles, layer `emsr657-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,881) |
| `product_type` | `DEL` (1,881) |
| `event_type` | `5-Flood` (1,881) |
| `obj_desc` | `Riverine flood` (1,881) |
| `notation` | `Flooded area` (989), `Previous flooded area` (892) |
| `det_method` | `Semi-automatic extraction` (1,881) |
| `dmg_src_name` | `RADARSAT-2` (1,066), `Sentinel-1` (390), `PAZ-1` (328), `COSMO-SkyMed` (97) |

## Provenance

From the EMS Rapid Mapping API record of EMSR657 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR657_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR657_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR657_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR657_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR657_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR657_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR657_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr657/emsr657-observed-event/collection.json).
