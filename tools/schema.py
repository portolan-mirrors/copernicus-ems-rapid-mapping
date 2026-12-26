"""Column meanings, each quoted or condensed from the EMS product manual.

MANUAL is the JRC Technical Report "Manual for CEMS-Rapid Mapping Products"
(EUR 30370 EN, 2020), section 4 (vector data model). A meaning in quotes is
the manual's wording. The columns that stage.py adds are described from the
code that writes them. A column with no entry here is published with no
description, and the docs say so.
"""
from __future__ import annotations

MANUAL = "https://doi.org/10.2760/29876"
MANUAL_TITLE = ("Joubert-Boitat, I., Wania, A., Dalmasso, S., Manual for CEMS-Rapid Mapping "
                "Products, EUR 30370 EN, Publications Office of the European Union, 2020")
MANUAL_PDF = ("https://op.europa.eu/o/opportal-service/download-handler?"
              "identifier=9e103afd-fd56-11ea-b44f-01aa75ed71a1&format=pdf&language=en")
DAMAGE_CAVEAT = ("damage information provided by the Copernicus EMS service should be intended "
                 "as a proxy and near-real time estimation for damage, and not as ground truth data")

_SRC = ("Added by this mirror from the package's `source` table, joined on `{key}`: the {what} "
        "of the data source used to extract the {use}.")

COLUMNS = {
    # Added by tools/stage.py
    "activation": "Activation code (EMSR number) of the product package. Added by this mirror.",
    "aoi_number": "Number of the area of interest (AOI) inside the activation. Added by this mirror from the API.",
    "aoi_name": "Name of the AOI, as the API gives it. Added by this mirror.",
    "product_type": ("Product type, from the API: FEP = First Estimate, DEL = Delineation, "
                     "GRA = Grading, REF = Reference (quoted from the API description). A few activations "
                     "also have GRM, ground movement, which the API description does not list; that "
                     "meaning comes from its packages (`groundMovementA` layers). Added by this mirror."),
    "product": ("Product of the package, from its file name: `DEL_PRODUCT`, `GRA_PRODUCT`, "
                "`FEP_PRODUCT` for the first product, `DEL_MONIT01`, `GRA_MONIT02`, ... for "
                "monitoring products. Added by this mirror."),
    "monitoring_number": "Monitoring number of the product, 0 for the first product (API `monitoringNumber`). Added by this mirror.",
    "product_version": "Version number of the product package (API `version.number`); the API serves the latest version only. Added by this mirror.",
    "source_layer": ("EMS layer the row comes from, without the package prefix and version "
                     "(for example `observedEventA`; the last letter is A = area, L = line, P = point). Added by this mirror."),
    "source_file": "Name of the product package (zip) the row comes from. Added by this mirror.",
    # Manual, section 4
    "event_type": ("\"type of crisis or disaster event\" (manual 4.3.1), coded as `<n>-<name>`, for "
                   "example `5-Flood`; the list is the manual's adjusted EM-DAT classification (Annex 6)."),
    "obj_desc": "\"subtype of crisis or disaster event\" (manual 4.3.1), for example `Riverine flood`.",
    "det_method": ("\"methodology used to extract or derive the spatial information as defined by "
                   "the categories: (1) photo-interpretation, (2) semi-automatic extraction, "
                   "(3) automatic extraction, (4) modelling\" (manual 4.3.1)."),
    "notation": ("\"Any complementary information related to the dataset\" (alias Comment, "
                 "manual 4.3.1). In observed-event layers it names what the feature shows, for "
                 "example `Flooded area`, `Flood trace`, `Burnt area`."),
    "dmg_src_id": ("\"foreign key (FK) whose values uniquely relate to the values of the primary key "
                   "(src_id) of the SOURCE table. It indicates the data source used to extract the "
                   "damage information\" (manual 4.3.1). 997 means not applicable."),
    "or_src_id": ("\"foreign key (FK) whose values uniquely relate to the values of the primary key "
                  "(src_id) of the SOURCE table. It indicates the data source used to extract the "
                  "reference (pre-event) spatial information\" (manual 4.2.3)."),
    "area": ("\"Area Affected by the Event\", \"area expressed in hectare\" (manual 4.3.1). A few "
             "packages store it as text with a decimal comma; the mirror reads those as numbers."),
    "obj_type": ("Element type (manual section 4): the type of built-up, facility, transport, "
                 "land-use or crisis element, coded as `<n>-<name>` from the manual's Annex 6; in "
                 "image footprint layers `Image Footprint` or a not-analysed reason."),
    "name": "\"name of the element, if any is available or exists\" (manual 4.4.1).",
    "info": "\"Ancillary attribute\", the subtype of the element, coded as `<n>-<name>` from the manual's Annex 6 (manual 4.4.1).",
    "damage_gra": ("\"Damage Grading\": \"(1) destroyed, (2) damaged, (3) possibly damaged, (4) No "
                   "visible damage, (5) Not Analysed (if no damage assessment was carried out)\" "
                   "(manual 4.4.1). In land-use layers of wildfire activations EMS uses burn "
                   "severity classes instead (for example `Moderate damage`)."),
    "cd_value": "\"Change Detection Value\": (0) New, (1) Changed, (2) No longer present, (3) Unchanged, or Not applicable (manual 4.3.2).",
    "real": "Building block extent: (1) real extent, (2) representation only (reduced to avoid an overlap with roads), or Not applicable (manual 4.4.1).",
    "emsr_id": "\"unique activation code assigned by Copernicus EMS Rapid Mapping\" (manual 4.2.2).",
    "glide_no": "\"a globally common Unique ID code for disasters\" (GLIDE number), or `Not Applicable` (manual 4.2.2).",
    "area_id": "\"ID assigned to the map set\" (area of interest ID, manual 4.2.2).",
    "locality": "\"name given to the map set, usually the name of the largest populated area inside the area of interest\" (manual 4.2.2).",
    "map_type": "\"type of product requested\" (reference, first estimate, delineation, grading, and their monitoring products; manual 4.2.2).",
    "value": ("In flood depth layers (`floodDepthA`, and `waterDepthA` in 2023), the water depth "
              "class in metres, for example `0.50 - 1.00`. The 2020 manual does not describe these "
              "layers; this meaning comes from the layer name and its values. In `groundMovementA` "
              "(ground movement products, `GRM`), the line-of-sight displacement class, for "
              "example `0 to 0.05`; the package does not state the unit. Null in other layers."),
    "elev": ("\"elevation in meters\" (manual 4.5.2). Some packages (EMSR751) store it as text; "
             "the mirror reads those as numbers."),
    "simplified": ("Not in the 2020 manual. The EMS map styles (the SLD files in each package) "
                   "class features on it for the map legend, with values such as `Local roads` "
                   "and `Long-distance pipelines or lines`."),
    "elem_count": ("Not in the 2020 manual and given no definition by EMS. In ancillary crisis "
                   "points it holds a number, for example `40` on a temporary camp."),
    "geometry": "Feature geometry, EPSG:4326 (WGS 84 longitude and latitude), as delivered.",
    "bbox": "Bounding box of the geometry (GeoParquet 1.1 covering column), added by this mirror.",
}
for _pre, _use in (("or", "reference (pre-event) spatial information"),
                   ("dmg", "damage information")):
    _key = f"{_pre}_src_id"
    COLUMNS[f"{_pre}_src_name"] = _SRC.format(key=_key, what="name (`source_nam`)", use=_use)
    COLUMNS[f"{_pre}_src_date"] = _SRC.format(key=_key, what="date, dd/mm/yyyy (`src_date`)", use=_use)
    COLUMNS[f"{_pre}_src_time"] = _SRC.format(key=_key, what="acquisition time, UTC (`source_tm`)", use=_use)
    COLUMNS[f"{_pre}_src_resolution"] = _SRC.format(key=_key, what="pixel size (`sensor_res`)", use=_use)
    COLUMNS[f"{_pre}_src_phase"] = _SRC.format(key=_key, what="event phase, Pre-event or Post-event (`eventphase`)", use=_use)
    COLUMNS[f"{_pre}_src_charter_id"] = _SRC.format(key=_key, what="International Charter activation id (`charter_id`)", use=_use)

# Columns added to the combined collections by tools/combine.py.
COMBINED_COLUMNS = {
    "category": "Hazard category of the activation, from the API (`category`), for example `Flood`.",
    "subcategory": "Hazard subcategory of the activation, from the API (`subCategory`).",
    "countries": "Countries of the activation, from the API (`countries`), as a list.",
    "activation_name": "Name of the activation, from the API (`name`).",
    "event_time": "Time of the event, UTC, from the API (`eventTime`).",
    "activation_time": "Time of the activation, UTC, from the API (`activationTime`).",
    "activation_year": "Year of `activation_time`. For Flood, Wildfire and Storm it is also the year directory of the activation in this catalog.",
}


def describe(name: str) -> str | None:
    return COLUMNS.get(name) or COMBINED_COLUMNS.get(name)
