# EMSR668 Flood in Norway: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR668](https://mapping.emergency.copernicus.eu/activations/EMSR668/), Flood in Norway (Flood, Norway): 801 features from 7 product package(s), AOI 01 Drammen, 02 Amot, 03 Honefoss, 04 Jordet, 05 Alta. Rows by `notation`: Flooded area (642), Previous flooded area (159). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR668. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR668] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr668-observed-event.parquet` (GeoParquet), `emsr668-observed-event.pmtiles` (tiles, layer `emsr668-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (642), `previousObservedEventA` (159) |
| `product_type` | `DEL` (801) |
| `event_type` | `5-Flood` (801) |
| `obj_desc` | `Riverine flood` (801) |
| `notation` | `Flooded area` (642), `Previous flooded area` (159) |
| `det_method` | `Photo-interpretation` (463), `Semi-automatic extraction` (338) |
| `dmg_src_name` | `COSMO-SkyMed` (405), `RADARSAT-2` (251), `Sentinel-1` (145) |

## Provenance

From the EMS Rapid Mapping API record of EMSR668 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR668_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR668_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR668_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR668_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR668_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR668_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR668_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr668/emsr668-observed-event/collection.json).
