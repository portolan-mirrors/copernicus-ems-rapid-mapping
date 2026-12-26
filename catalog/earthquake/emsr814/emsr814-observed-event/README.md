# EMSR814 Earthquake in Guatemala: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR814](https://mapping.emergency.copernicus.eu/activations/EMSR814/), Earthquake in Guatemala (Earthquake, Guatemala): 796 features from 7 product package(s), AOI 03 Santa maria de Jesus, 11 Amatitlan, 12 Palin, 14 Volcan de Agua, 15 Santa maria de Jesus East. Rows by `notation`: Not Applicable (796). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR814. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR814] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr814-observed-event.parquet` (GeoParquet), `emsr814-observed-event.pmtiles` (tiles, layer `emsr814-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (796) |
| `product_type` | `GRA` (796) |
| `event_type` | `6-Mass Movement` (796) |
| `obj_desc` | `Landslide` (796) |
| `notation` | `Not Applicable` (796) |
| `det_method` | `Photo-interpretation` (796) |
| `dmg_src_name` | `Pleiades Neo` (573), `WorldView-2` (187), `Pleiades-1A-1B` (36) |

## Provenance

From the EMS Rapid Mapping API record of EMSR814 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR814_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR814_AOI11_GRA_MONIT02_v1.zip`: AOI 11, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_MONIT01_v1.zip`: AOI 12, Grading, monitoring 1, version 1
- `EMSR814_AOI12_GRA_MONIT02_v1.zip`: AOI 12, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR814_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR814_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-observed-event/collection.json).
