# EMSR665 Flood in Bosnia and Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR665](https://mapping.emergency.copernicus.eu/activations/EMSR665/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 339 features from 2 product package(s), AOI 01 Prijedor, 02 Bihac. Rows by `notation`: Flooded area (339). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR665. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR665] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr665-observed-event.parquet` (GeoParquet), `emsr665-observed-event.pmtiles` (tiles, layer `emsr665-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (339) |
| `product_type` | `DEL` (339) |
| `event_type` | `5-Flood` (339) |
| `obj_desc` | `Riverine flood` (207), `Flash flood` (132) |
| `notation` | `Flooded area` (339) |
| `det_method` | `Semi-automatic extraction` (207), `Photo-interpretation` (132) |
| `dmg_src_name` | `RADARSAT-2` (207), `COSMO-SkyMed` (132) |

## Provenance

From the EMS Rapid Mapping API record of EMSR665 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR665_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR665_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr665/emsr665-observed-event/collection.json).
