# EMSR776 Flood in Panama: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR776](https://mapping.emergency.copernicus.eu/activations/EMSR776/), Flood in Panama (Flood, Panama): 684 features from 2 product package(s), AOI 01 Tonosi. Rows by `source_layer`: floodDepthA (345), observedEventA (227), maximumFloodExtentA (112). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR776. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR776] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr776-observed-event.parquet` (GeoParquet), `emsr776-observed-event.pmtiles` (tiles, layer `emsr776-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (345), `observedEventA` (227), `maximumFloodExtentA` (112) |
| `product_type` | `DEL` (684) |
| `event_type` | `<null>` (345), `5-Flood` (339) |
| `obj_desc` | `Estimated Flood Depth` (345), `Flash flood` (339) |
| `notation` | `<null>` (345), `Flooded area` (227), `Maximum flood extent` (112) |
| `det_method` | `Semi-automatic extraction` (684) |
| `dmg_src_name` | `Not Applicable` (457), `COSMO-SkyMed Second Generation` (227) |
| `value` | `<null>` (339), `Below 0.50` (270), `0.50 - 1.00` (54), `1.00 - 2.00` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR776 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR776_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR776_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr776/emsr776-observed-event/collection.json).
