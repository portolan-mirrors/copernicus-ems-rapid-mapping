# EMSR684 Flood in Sweden: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR684](https://mapping.emergency.copernicus.eu/activations/EMSR684/), Flood in Sweden (Flood, Sweden): 382 features from 5 product package(s), AOI 01 Mora, 05 Marma, 06 Soderfors, 07 Tarnsjo, 08 Sundborn. Rows by `notation`: Flooded area (382). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR684. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR684] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr684-observed-event.parquet` (GeoParquet), `emsr684-observed-event.pmtiles` (tiles, layer `emsr684-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (382) |
| `product_type` | `DEL` (382) |
| `event_type` | `5-Flood` (382) |
| `obj_desc` | `Riverine flood` (382) |
| `notation` | `Flooded area` (382) |
| `det_method` | `Semi-automatic extraction` (373), `Photo-interpretation` (9) |
| `dmg_src_name` | `RADARSAT-2` (341), `COSMO-SkyMed` (41) |

## Provenance

From the EMS Rapid Mapping API record of EMSR684 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR684_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR684_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR684_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR684_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR684_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr684/emsr684-observed-event/collection.json).
