# EMSR674 Wildfire in Eastern Peloponnese Region, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR674](https://mapping.emergency.copernicus.eu/activations/EMSR674/), Wildfire in Eastern Peloponnese Region, Greece (Wildfire, Greece; event 2023-07-17, activated 2023-07-18): 117 features from 1 product package(s), AOI 01 Isthmia. Rows by `damage_gra`: Affected (117). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR674. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR674] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr674-natural-land-use.parquet` (GeoParquet), `emsr674-natural-land-use.pmtiles` (tiles, layer `emsr674-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (117) |
| `product_type` | `GRA` (117) |
| `notation` | `Not Applicable` (117) |
| `det_method` | `Automatic extraction` (117) |
| `damage_gra` | `Affected` (117) |
| `obj_type` | `2-Agricultural Areas` (64), `3-Forests and Semi-natural Areas` (28), `998-Other` (25) |
| `info` | `242-Complex cultivation patterns` (43), `998-Other` (25), `323-Sclerophyllous vegetation` (18), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (17) |
| `dmg_src_name` | `Pleiades-1A-1B` (117) |
| `or_src_name` | `CLC` (117) |

## Provenance

From the EMS Rapid Mapping API record of EMSR674 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-natural-land-use/collection.json).
