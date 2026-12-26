# EMSR775 Flood in Norway: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR775](https://mapping.emergency.copernicus.eu/activations/EMSR775/), Flood in Norway (Flood, Norway; event 2024-10-31, activated 2024-10-30): 1 features from 1 product package(s), AOI 11 Viksdalen. Rows by `notation`: Not Applicable (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR775. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR775] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr775-observed-event.parquet` (GeoParquet), `emsr775-observed-event.pmtiles` (tiles, layer `emsr775-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1) |
| `product_type` | `DEL` (1) |
| `event_type` | `6-Mass Movement` (1) |
| `obj_desc` | `Landslide` (1) |
| `notation` | `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR775 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr775/emsr775-observed-event/collection.json).
