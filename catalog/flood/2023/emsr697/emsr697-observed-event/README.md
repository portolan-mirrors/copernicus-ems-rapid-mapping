# EMSR697 Flood in Thessaly and Sterea Ellada regions, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR697](https://mapping.emergency.copernicus.eu/activations/EMSR697/), Flood in Thessaly and Sterea Ellada regions, Greece (Flood, Greece): 6,618 features from 2 product package(s), AOI 01 Lamia, 04 Istiaia. Rows by `source_layer`: waterDepthA (6,232), waterExtentA (210), observedEventA (176). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR697. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR697] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr697-observed-event.parquet` (GeoParquet), `emsr697-observed-event.pmtiles` (tiles, layer `emsr697-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (6,232), `waterExtentA` (210), `observedEventA` (176) |
| `product_type` | `DEL` (6,618) |
| `event_type` | `<null>` (6,442), `5-Flood` (176) |
| `obj_desc` | `Water Depth` (6,232), `Water Extent` (210), `Flash flood` (109), `Riverine flood` (67) |
| `notation` | `<null>` (6,232), `Flooded area` (176), `Not Applicable` (113), `997` (97) |
| `det_method` | `Semi-automatic extraction` (6,618) |
| `dmg_src_name` | `Not Applicable` (6,442), `COSMO-SkyMed` (109), `PAZ-1` (67) |
| `value` | `0.50 - 1.00` (3,301), `1.00 - 2.00` (1,813), `2.00 - 4.00` (634), `<null>` (386) |

## Provenance

From the EMS Rapid Mapping API record of EMSR697 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR697_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR697_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr697/emsr697-observed-event/collection.json).
