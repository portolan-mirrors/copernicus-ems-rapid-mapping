# EMSR854 Flood in Bosnia and Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR854](https://mapping.emergency.copernicus.eu/activations/EMSR854/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina; event 2026-01-06, activated 2026-01-05): 1,844 features from 1 product package(s), AOI 02 Capljina. Rows by `source_layer`: floodDepthA (1,337), modelledEventA (447), observedEventA (60). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR854. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR854] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr854-observed-event.parquet` (GeoParquet), `emsr854-observed-event.pmtiles` (tiles, layer `emsr854-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,337), `modelledEventA` (447), `observedEventA` (60) |
| `product_type` | `DEL` (1,844) |
| `event_type` | `<null>` (1,337), `5-Flood` (507) |
| `obj_desc` | `Estimated Flood Depth` (1,337), `Riverine flood` (507) |
| `notation` | `<null>` (1,337), `Flooded area` (507) |
| `det_method` | `Modelling` (1,784), `Semi-automatic extraction` (60) |
| `dmg_src_name` | `Not Applicable` (1,784), `COSMO-SkyMed` (60) |
| `value` | `Below 0.50` (601), `<null>` (507), `0.50 to 1.00` (280), `2.00 to 4.00` (186) |

## Provenance

From the EMS Rapid Mapping API record of EMSR854 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr854/emsr854-observed-event/collection.json).
