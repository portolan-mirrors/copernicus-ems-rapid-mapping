# EMSR858 Flood in  Southern Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR858](https://mapping.emergency.copernicus.eu/activations/EMSR858/), Flood in  Southern Italy (Flood, Italy): 1,226 features from 7 product package(s), AOI 08 Muravera, 10 Orosei, 12 Capo Comino, 13 Quirra, 14 Capoterra. Rows by `source_layer`: floodDepthA (618), observedEventA (372), modelledEventA (236). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR858. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR858] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr858-observed-event.parquet` (GeoParquet), `emsr858-observed-event.pmtiles` (tiles, layer `emsr858-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (618), `observedEventA` (372), `modelledEventA` (236) |
| `product_type` | `DEL` (1,045), `GRA` (181) |
| `event_type` | `<null>` (618), `5-Flood` (608) |
| `obj_desc` | `Estimated Flood Depth` (618), `Riverine flood` (534), `Flash flood` (74) |
| `notation` | `<null>` (618), `Flooded area` (525), `Flood trace` (83) |
| `det_method` | `Modelling` (854), `Semi-automatic extraction` (272), `Photo-interpretation` (100) |
| `dmg_src_name` | `Not Applicable` (854), `ICEYE` (191), `WorldView-2` (74), `Pleiades-1A-1B` (56) |
| `value` | `<null>` (608), `Below 0.50` (311), `0.50 to 1.00` (175), `1.00 to 2.00` (102) |

## Provenance

From the EMS Rapid Mapping API record of EMSR858 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR858_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR858_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR858_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR858_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR858_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR858_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR858_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-observed-event/collection.json).
