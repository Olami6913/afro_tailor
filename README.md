# Verified Tailor Feature – Afro Tailor App

This module contains the verification logic for identifying whether a tailor on the Afro Tailor platform is considered **verified**. The verification is based on several key criteria that ensure authenticity, reliability, and professionalism.

---

## ✅ Verification Criteria

A tailor is verified if they meet **all** of the following requirements:

1. **Valid government ID**
2. **Business registration**
3. **At least 3 portfolio photos**
4. **Contact information verified**
5. **Address verified**
6. **Completed at least 5 customer orders**
7. **At least one customer review or feedback**

---

## 📄 Files Included

### **1. verified.py**
This file defines the `VerificationCriteria` class using Python `dataclasses`.

It contains:
- Verification data fields  
- A method `is_verified()` to determine if a tailor qualifies  
- A method `verification_status()` to explain why a tailor is not verified  

This file holds the **main feature logic**.

---

### **2. test_verified.py**
This file demonstrates a simple example of how the verification feature works.  
It imports the class from `verified.py`, creates a sample tailor, and prints:

- Whether the tailor is verified  
- The verification status  

---

## ▶️ Example Output

Running the test file:

```bash
python3 test_verified.py