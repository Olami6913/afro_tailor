from verified import VerificationCriteria

tailor = VerificationCriteria(
    valid_government_id=True,
    business_registration=True,
    portfolio_photos=["p1.jpg","p2.jpg","p3.jpg"],
    contact_info_verified=True,
    address_verified=True,
    completed_orders=5,
    customer_feedback=["Excellent work"]
)

print("Is the tailor verified?", tailor.is_verified())
print("Verification status:", tailor.verification_status())