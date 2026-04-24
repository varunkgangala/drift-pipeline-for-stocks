from scipy.stats import ks_2samp
def detect_drift(ref,curr,column="returns"):
    stat,p_value=ks_2samp(ref[column],curr[column])
    return {"p_value":p_value,"drift":p_value<0.05}