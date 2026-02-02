from pydantic import BaseModel, Field

class SizingRequest(BaseModel):
    panel_voc: float = Field(..., description="Open Circuit Voltage (V)")
    panel_temp_coeff: float = Field(..., description="Temperature Coefficient (%/C)")
    inv_max_voltage: float = Field(..., description="Inverter Max Input Voltage (V)")
    modules_per_string: int = Field(..., gt=0)
    min_temp_c: float = Field(default=10.0)

class SizingResponse(BaseModel):
    valid: bool
    max_string_voltage: float
    status: str
