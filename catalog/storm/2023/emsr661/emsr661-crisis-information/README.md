# EMSR661 Storm in Myanmar: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar; activated 2023-05-12): 1 features from 1 product package(s), AOI 06 Mrauk. Rows by `obj_desc`: Temporary camp (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR661] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr661-crisis-information.parquet` (GeoParquet), `emsr661-crisis-information.pmtiles` (tiles, layer `emsr661-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (1) |
| `product_type` | `GRA` (1) |
| `obj_desc` | `Temporary camp` (1) |
| `notation` | `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (1) |
| `obj_type` | `Camp` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (1) |
| `or_src_name` | `Pleiades-1A-1B` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR661 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`. The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-crisis-information/collection.json).
