# EMSR805 Tropical Cyclone ERICK-25 in Mexico: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR805](https://mapping.emergency.copernicus.eu/activations/EMSR805/), Tropical Cyclone ERICK-25 in Mexico (Storm, Mexico): 2,065 features from 2 product package(s), AOI 01 Acapulco, 03 Corralero. Rows by `source_layer`: floodDepthA (1,528), observedEventA (537). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR805. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR805] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr805-observed-event.parquet` (GeoParquet), `emsr805-observed-event.pmtiles` (tiles, layer `emsr805-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,528), `observedEventA` (537) |
| `product_type` | `DEL` (2,065) |
| `event_type` | `<null>` (1,528), `5-Flood` (537) |
| `obj_desc` | `Estimated Flood Depth` (1,528), `Riverine flood` (537) |
| `notation` | `<null>` (1,528), `Flooded area` (537) |
| `det_method` | `Semi-automatic extraction` (2,065) |
| `dmg_src_name` | `Not Applicable` (1,528), `COSMO-SkyMed` (339), `ICEYE` (154), `Sentinel-1` (44) |
| `value` | `Below 0.50` (791), `<null>` (537), `0.50 - 1.00` (283), `1.00 - 2.00` (202) |

## Provenance

From the EMS Rapid Mapping API record of EMSR805 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR805_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR805_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr805/emsr805-observed-event/collection.json).
