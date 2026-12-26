# EMSR713 Flood in Saarland region,  Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR713](https://mapping.emergency.copernicus.eu/activations/EMSR713/), Flood in Saarland region,  Germany (Flood, Germany; event 2024-01-02, activated 2024-01-03): 556 features from 1 product package(s), AOI 01 Prims River. Rows by `source_layer`: waterDepthA (417), waterExtentA (84), observedEventA (55). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR713. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR713] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr713-observed-event.parquet` (GeoParquet), `emsr713-observed-event.pmtiles` (tiles, layer `emsr713-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (417), `waterExtentA` (84), `observedEventA` (55) |
| `product_type` | `DEL` (556) |
| `event_type` | `<null>` (501), `5-Flood` (55) |
| `obj_desc` | `Water Depth` (417), `Water Extent` (84), `Riverine flood` (55) |
| `notation` | `<null>` (417), `997` (84), `Flooded area` (55) |
| `det_method` | `Semi-automatic extraction` (556) |
| `dmg_src_name` | `Not Applicable` (501), `Sentinel-1` (55) |
| `value` | `0.15 - 0.50` (170), `<null>` (139), `1.00 - 2.00` (112), `0.50 - 1.00` (110) |

## Provenance

From the EMS Rapid Mapping API record of EMSR713 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr713/emsr713-observed-event/collection.json).
