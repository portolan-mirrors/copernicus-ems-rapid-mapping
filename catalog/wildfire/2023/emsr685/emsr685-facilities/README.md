# EMSR685 Fire in Tenerife, Spain: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR685](https://mapping.emergency.copernicus.eu/activations/EMSR685/), Fire in Tenerife, Spain (Wildfire, Spain; event 2023-08-15, activated 2023-08-16): 18 features from 1 product package(s), AOI 01 Candelaria. Rows by `damage_gra`: Possibly damaged (18). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR685. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR685] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr685-facilities.parquet` (GeoParquet), `emsr685-facilities.pmtiles` (tiles, layer `emsr685-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (16), `facilitiesA` (2) |
| `product_type` | `GRA` (18) |
| `notation` | `Not Applicable` (18) |
| `det_method` | `Photo-interpretation` (18) |
| `damage_gra` | `Possibly damaged` (18) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (16), `24-Other Civil Engineering Works` (2) |
| `info` | `2214-Long-distance electricity lines` (15), `2412-Other sport and recreation constructions` (2), `221-Long-distance pipelines, communication and electricity lines` (1) |
| `dmg_src_name` | `GeoEye-1` (17), `WorldView-3` (1) |
| `or_src_name` | `Open Street Map` (18) |

## Provenance

From the EMS Rapid Mapping API record of EMSR685 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-facilities/collection.json).
