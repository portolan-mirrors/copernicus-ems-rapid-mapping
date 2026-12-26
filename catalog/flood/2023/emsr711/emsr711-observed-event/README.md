# EMSR711 Flood in southwestern France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `waterExtentA`, `maximumWaterExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR711](https://mapping.emergency.copernicus.eu/activations/EMSR711/), Flood in southwestern France (Flood, France): 8,663 features from 6 product package(s), AOI 01 Rochefort, 02 Saintes, 03 Angouleme. Rows by `notation`: Flooded area (4,519), 997 (3,282), Not Applicable (862). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR711. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR711] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr711-observed-event.parquet` (GeoParquet), `emsr711-observed-event.pmtiles` (tiles, layer `emsr711-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `AREA_HA`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_HA`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (4,519), `waterExtentA` (3,760), `maximumWaterExtentA` (384) |
| `product_type` | `DEL` (8,040), `FEP` (623) |
| `event_type` | `5-Flood` (4,519), `<null>` (4,144) |
| `obj_desc` | `Riverine flood` (4,519), `Water Extent` (3,760), `Maximum Water Extent` (384) |
| `notation` | `Flooded area` (4,519), `997` (3,282), `Not Applicable` (862) |
| `det_method` | `Semi-automatic extraction` (8,663) |
| `dmg_src_name` | `Not Applicable` (4,144), `RADARSAT-2` (2,650), `COSMO-SkyMed` (990), `Sentinel-1` (623) |

## Provenance

From the EMS Rapid Mapping API record of EMSR711 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR711_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR711_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR711_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR711_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR711_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR711_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr711/emsr711-observed-event/collection.json).
