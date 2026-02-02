from fastapi import APIRouter
from app.schemas.sizing import SizingRequest, SizingResponse
from sungrid_core.pv.models import PanelSpecs, InverterSpecs
from sungrid_core.pv.sizing import StringSizer

router = APIRouter()

@router.post("/validate-string", response_model=SizingResponse)
def check_string_sizing(payload: SizingRequest):
    """
    Validates a proposed string configuration.
    """
    # 1. Map API Request to Core Models
    panel = PanelSpecs("Generic", 0, payload.panel_voc, 0, payload.panel_temp_coeff)
    inv = InverterSpecs("Generic", payload.inv_max_voltage, 0, 0)
    
    # 2. Execute Logic
    sizer = StringSizer(panel, inv, payload.min_temp_c)
    result = sizer.validate(payload.modules_per_string)
    
    return result
