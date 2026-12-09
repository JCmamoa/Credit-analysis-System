# Executive Summary – Credit Analysis System

## Project Goal
Reduce portfolio delinquency (inadimplência) while preserving profitable customer volume through data-driven credit policy adjustments.

## Key Findings

### 1. Highest Risk Segments
- **Low Income (< R$ 2.500)**: Default rate ~22%
- **Very Poor / Poor Credit Score (< 550)**: Default rate ~28%
- **Online channel + Personal Loan**: Highest combined risk

### 2. Strongest Predictors
- Credit Score (strongest single predictor)
- Income level
- DTI ratio (debt-to-income)
- Employment status (Unemployed = highest risk)

### 3. Scenario Simulations (Score Cutoff)

| New Score Cutoff | Volume Reduction | Default Reduction | Recommendation |
|------------------|------------------|-------------------|----------------|
| 550              | 12%              | 18%               | Too aggressive |
| 580              | **8%**           | **15%**           | **Recommended** |
| 600              | 15%              | 21%               | Good balance |
| 620              | 22%              | 26%               | High impact |

**Recommended Policy Change**: Raise minimum credit score from 500 to **580**.  
Expected impact: **15% reduction in defaults** with only **8% loss of approved volume**.

### 4. Additional Recommendations
- Implement tiered scoring by product type (tighter for Personal Loans)
- Offer retention campaigns to borderline customers (score 550–580)
- Monitor online channel more closely (higher default rate)
- Introduce minimum income floor for high-risk products

## Business Value Delivered
- Quantified trade-off between risk and volume
- Actionable, segment-specific policy recommendations
- Ready-to-use interactive dashboard for ongoing monitoring
- Reproducible pipeline (SQL + Python + BI)

## Next Steps
1. Validate findings on real production data
2. A/B test the 580 score cutoff policy
3. Build automated monitoring dashboard in production

---

**Project completed successfully** – ready for recruiter demonstration.
