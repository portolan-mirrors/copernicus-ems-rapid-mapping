# EMSR789 Flood in Ecuador: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR789](https://mapping.emergency.copernicus.eu/activations/EMSR789/), Flood in Ecuador (Flood, Ecuador): 9,405 features from 16 product package(s), AOI 01 Tosagua, 02 Portoviejo, 05 Poza Honda dam, 06 Pinas, 11 Olmedo. Rows by `notation`: null on 3,223; Maximum flood extent (3,198), Flooded area (2,565), Not Applicable (340), and 1 more values (79 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR789. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR789] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr789-observed-event.parquet` (GeoParquet), `emsr789-observed-event.pmtiles` (tiles, layer `emsr789-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (3,223), `maximumFloodExtentA` (3,198), `observedEventA` (2,984) |
| `product_type` | `DEL` (8,982), `GRA` (423) |
| `event_type` | `5-Flood` (5,842), `<null>` (3,223), `6-Mass Movement` (340) |
| `obj_desc` | `Coastal flood` (4,349), `Estimated Flood Depth` (3,223), `Riverine flood` (1,493), `Landslide` (338) |
| `notation` | `<null>` (3,223), `Maximum flood extent` (3,198), `Flooded area` (2,565), `Not Applicable` (340) |
| `det_method` | `Semi-automatic extraction` (8,982), `Photo-interpretation` (423) |
| `dmg_src_name` | `Not Applicable` (6,421), `Sentinel-1` (950), `COSMO-SkyMed Second Generation` (898), `Pleiades-1A-1B` (423) |
| `value` | `<null>` (6,182), `Below 0.50` (2,653), `0.50 - 1.00` (328), `1.00 - 2.00` (120) |

## Provenance

From the EMS Rapid Mapping API record of EMSR789 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR789_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR789_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR789_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR789_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR789_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR789_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR789_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR789_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR789_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR789_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR789_AOI02_DEL_MONIT05_v1.zip`: AOI 02, Delineation, monitoring 5, version 1
- `EMSR789_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR789_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR789_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR789_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR789_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-observed-event/collection.json).
