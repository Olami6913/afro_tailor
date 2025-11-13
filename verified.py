from dataclasses import dataclass, field
from typing import List

@dataclass
class VerificationCriteria:
    valid_government_id: bool
    business_registration: bool
    portfolio_photos: List[str] = field(default_factory=list)
    contact_info_verified: bool = False
    address_verified: bool = False
    completed_orders: int = 0
    customer_feedback: List[str] = field(default_factory=list)

    def is_verified(self) -> bool:
        return (
            self.valid_government_id and
            self.business_registration and
            len(self.portfolio_photos) >= 3 and
            self.contact_info_verified and
            self.address_verified and
            self.completed_orders >= 5 and
            len(self.customer_feedback) > 0
        )

    def verification_status(self) -> str:
        if not self.valid_government_id: return "Missing government ID"
        if not self.business_registration: return "No business registration"
        if len(self.portfolio_photos) < 3: return "Not enough portfolio photos"
        if not self.contact_info_verified: return "Contact info not verified"
        if not self.address_verified: return "Address not verified"
        if self.completed_orders < 5: return "Not enough completed orders"
        if len(self.customer_feedback) == 0: return "No customer feedback"
        return "Verified"