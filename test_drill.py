"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():

    s=pd.Series([10,20,np.nan,40])
    result=clean_column(s) 
    assert result.isna().sum() == 0
    assert result.iloc[2] == s.median()




def test_compute_revenue():
    
    quantity=pd.Series([2,4,6])
    price=pd.Series([20,30,40])
    result=compute_revenue( quantity , price )

    expected=pd.Series([40,120,240])
    assert result.equals(expected)


