# Phase 2: Scope and Asset Inventory

**Scope:** the mobile wallet, the merchant payment gateway, the AWS environment, supporting corporate IT, and the key suppliers (payment processor and outsourced call center). Ratings: 1 = low, 2 = medium, 3 = high for Confidentiality (C), Integrity (I) and Availability (A).

| **Critical asset**                                          | **C** | **I** | **A** | **Total** | **Why it matters**                                                             |
|-------------------------------------------------------------|-------|-------|-------|-----------|--------------------------------------------------------------------------------|
| Customer personal data (including national ID scans)        | 3     | 3     | 2     | 8         | Highly sensitive, regulated, and a prime target for theft and identity fraud.  |
| Payment gateway and wallet transaction platform             | 3     | 3     | 3     | 9         | The core product. Outage stops revenue; tampering means direct financial loss. |
| AWS cloud environment (admin console, IAM)                  | 3     | 3     | 3     | 9         | Whoever controls it controls every other asset.                                |
| Payment processor and tokenization vendor                   | 3     | 3     | 3     | 9         | Handles card data and is a single point of failure outside our direct control. |
| Backups and recovery data                                   | 3     | 3     | 3     | 9         | The last line of defense against ransomware, deletion and corruption.          |
| Source code and CI/CD pipeline                              | 2     | 3     | 2     | 7         | Integrity is vital: a malicious change reaches every customer.                 |
| Customer support platform and outsourced call center access | 3     | 2     | 2     | 7         | Broad human access to personal data across a supplier boundary.                |
| Staff laptops and email                                     | 2     | 2     | 2     | 6         | Common entry point for phishing, and holders of finance data.                  |

Rank assets by total: assets scoring 8 or 9 get the strictest controls and the most frequent review.
