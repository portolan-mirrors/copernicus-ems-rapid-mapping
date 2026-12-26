# EMSR722 Flood in Saarland region, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR722](https://mapping.emergency.copernicus.eu/activations/EMSR722/), Flood in Saarland region, Germany (Flood, Germany): 5,979 features from 7 product package(s), AOI 01 Blies, 02 Saar. Rows by `source_layer`: floodDepthA (3,635), maximumFloodExtentA (1,578), observedEventA (766). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR722. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR722] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr722-observed-event.parquet` (GeoParquet), `emsr722-observed-event.pmtiles` (tiles, layer `emsr722-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (3,635), `maximumFloodExtentA` (1,578), `observedEventA` (766) |
| `product_type` | `DEL` (5,979) |
| `event_type` | `<null>` (3,635), `5-Flood` (2,344) |
| `obj_desc` | `Estimated Flood Depth` (3,635), `Riverine flood` (2,190), `Flash flood` (154) |
| `notation` | `<null>` (3,635), `Maximum flood extent` (1,578), `Flooded area` (766) |
| `det_method` | `Semi-automatic extraction` (5,979) |
| `dmg_src_name` | `Not Applicable` (5,213), `RADARSAT-2` (424), `COSMO-SkyMed Second Generation` (129), `Sentinel-1` (112) |
| `value` | `<null>` (2,344), `Below 0.50` (1,412), `0.50 - 1.00` (1,259), `1.00 - 2.00` (715) |

## Provenance

From the EMS Rapid Mapping API record of EMSR722 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR722_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR722_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR722_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR722_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR722_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR722_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR722_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr722/emsr722-observed-event/collection.json).
