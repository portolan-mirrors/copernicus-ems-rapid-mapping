# EMSR717 Wildfires in Mexico: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR717](https://mapping.emergency.copernicus.eu/activations/EMSR717/), Wildfires in Mexico (Wildfire, Mexico; event 2024-03-28, activated 2024-04-06): 1,825 features from 24 product package(s), AOI 01 Benito Juarez, 02 La Ciruela. Rows by `notation`: Burnt area (1,336), Active Flames (425), Fire Fronts (64). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR717. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR717] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr717-observed-event.parquet` (GeoParquet), `emsr717-observed-event.pmtiles` (tiles, layer `emsr717-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,336), `observedEventP` (425), `observedEventL` (64) |
| `product_type` | `DEL` (1,677), `GRA` (146), `FEP` (2) |
| `event_type` | `8-Wildfire` (1,825) |
| `obj_desc` | `Forest Fire` (1,825) |
| `notation` | `Burnt area` (1,336), `Active Flames` (425), `Fire Fronts` (64) |
| `det_method` | `Photo-interpretation` (1,214), `Semi-automatic extraction` (611) |
| `dmg_src_name` | `GeoEye-1` (413), `WorldView-2` (370), `Pleiades-1A-1B` (336), `Pleiades Neo` (321) |

## Provenance

From the EMS Rapid Mapping API record of EMSR717 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-observed-event/collection.json).
