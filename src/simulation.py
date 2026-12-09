import pandas as pd

def simulate_score_cutoff(df, new_cutoff, original_cutoff=300):
    current_approved = df[df['credit_score'] >= original_cutoff]
    new_approved = df[df['credit_score'] >= new_cutoff]
    
    if len(current_approved) == 0: return {}
    
    vol_red = 1 - (len(new_approved) / len(current_approved))
    def_red = current_approved['default'].mean() - new_approved['default'].mean()
    
    return {
        'new_cutoff': new_cutoff,
        'volume_reduction_pct': round(vol_red * 100, 2),
        'default_reduction_pct': round(def_red * 100, 2),
        'new_default_rate': round(new_approved['default'].mean() * 100, 2)
    }
