# EMSR755 Flood in Brandenbourg, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR755](https://mapping.emergency.copernicus.eu/activations/EMSR755/), Flood in Brandenbourg, Germany (Flood, Germany; event 2024-09-14, activated 2024-09-13): 238 features from 1 product package(s), AOI 01 Guben. Rows by `source_layer`: floodDepthA (209), observedEventA (29). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR755. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR755] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr755-observed-event.parquet` (GeoParquet), `emsr755-observed-event.pmtiles` (tiles, layer `emsr755-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (209), `observedEventA` (29) |
| `product_type` | `DEL` (238) |
| `event_type` | `<null>` (209), `5-Flood` (29) |
| `obj_desc` | `Estimated Flood Depth` (209), `Riverine flood` (29) |
| `notation` | `<null>` (209), `Flooded area` (29) |
| `det_method` | `Semi-automatic extraction` (238) |
| `dmg_src_name` | `Not Applicable` (209), `COSMO-SkyMed` (29) |
| `value` | `2.00 - 4.00` (55), `Below 0.50` (52), `0.50 - 1.00` (51), `1.00 - 2.00` (50) |

## Provenance

From the EMS Rapid Mapping API record of EMSR755 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr755/emsr755-observed-event/collection.json).
