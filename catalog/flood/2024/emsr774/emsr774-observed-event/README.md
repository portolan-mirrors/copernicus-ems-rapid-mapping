# EMSR774 Floods in Veracruz, Mexico: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR774](https://mapping.emergency.copernicus.eu/activations/EMSR774/), Floods in Veracruz, Mexico (Flood, Mexico): 66,504 features from 9 product package(s), AOI 01 Tlacotalpan, 02 Minatitlan. Rows by `source_layer`: floodDepthA (36,544), maximumFloodExtentA (15,535), observedEventA (14,425). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR774. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR774] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr774-observed-event.parquet` (GeoParquet), `emsr774-observed-event.pmtiles` (tiles, layer `emsr774-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (36,544), `maximumFloodExtentA` (15,535), `observedEventA` (14,425) |
| `product_type` | `DEL` (66,504) |
| `event_type` | `<null>` (36,544), `5-Flood` (29,960) |
| `obj_desc` | `Estimated Flood Depth` (36,544), `Riverine flood` (29,960) |
| `notation` | `<null>` (36,544), `Maximum flood extent` (15,535), `Flooded area` (14,425) |
| `det_method` | `Semi-automatic extraction` (66,504) |
| `dmg_src_name` | `Not Applicable` (52,079), `Sentinel-1` (8,881), `COSMO-SkyMed` (4,415), `COSMO-SkyMed Second Generation` (1,129) |
| `value` | `<null>` (29,960), `Below 0.50` (21,615), `0.50 - 1.00` (7,368), `1.00 - 2.00` (5,334) |

## Provenance

From the EMS Rapid Mapping API record of EMSR774 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR774_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR774_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR774_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR774_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR774_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR774_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR774_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR774_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR774_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr774/emsr774-observed-event/collection.json).
