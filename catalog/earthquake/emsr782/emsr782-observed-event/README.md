# EMSR782 Earthquake in Vanuatu: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR782](https://mapping.emergency.copernicus.eu/activations/EMSR782/), Earthquake in Vanuatu (Earthquake, Vanuatu): 26 features from 2 product package(s), AOI 01 Port Vila, 03 Rentapao. Rows by `notation`: Not Applicable (26). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR782. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR782] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr782-observed-event.parquet` (GeoParquet), `emsr782-observed-event.pmtiles` (tiles, layer `emsr782-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (26) |
| `product_type` | `GRA` (26) |
| `event_type` | `6-Mass Movement` (26) |
| `obj_desc` | `Landslide` (26) |
| `notation` | `Not Applicable` (26) |
| `det_method` | `Photo-interpretation` (26) |
| `dmg_src_name` | `Pleiades Neo` (26) |

## Provenance

From the EMS Rapid Mapping API record of EMSR782 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR782_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR782_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-observed-event/collection.json).
