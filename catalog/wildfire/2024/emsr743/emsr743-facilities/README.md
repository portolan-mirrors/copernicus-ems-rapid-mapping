# EMSR743 Wildfire in Central Greece, Greece: facilities

The facilities layers (`facilitiesP`) of the Copernicus EMS Rapid Mapping activation [EMSR743](https://mapping.emergency.copernicus.eu/activations/EMSR743/), Wildfire in Central Greece, Greece (Wildfire, Greece; event 2024-07-29, activated 2024-07-30): 7 features from 1 product package(s), AOI 01 Petries. Rows by `damage_gra`: Possibly damaged (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR743. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR743] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr743-facilities.parquet` (GeoParquet), `emsr743-facilities.pmtiles` (tiles, layer `emsr743-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesP` (7) |
| `product_type` | `GRA` (7) |
| `notation` | `Not Applicable` (7) |
| `det_method` | `Photo-interpretation` (7) |
| `damage_gra` | `Possibly damaged` (7) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (7) |
| `info` | `23024-Power plant constructionsÂ Wind` (6), `2301-Constructions for mining or extraction` (1) |
| `dmg_src_name` | `GeoEye-1` (7) |
| `or_src_name` | `ESRI World Imagery` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR743 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-facilities/collection.json).
