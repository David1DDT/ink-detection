# Vesuvius Challenge - First Letters/Title Prize

## Submission
`results/prize_submission.png`

## Results
- **10 letter components** detected 
- **9 patches** of 64×64 pixels (0.5mm each)
- **Scale bar**: 0.5mm in each patch
- **Position**: Scroll 2, Z=2000

## Run
```bash
pip install vesuvius matplotlib numpy scipy
python3 vesuvius_submit.py
```

## Method
Intensity threshold (0.75) on 64×64 patches - no ML training, no hallucination risk.