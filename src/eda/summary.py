# src/eda/summary.py

import pandas as pd

def dataset_overview(df: pd.DataFrame) -> dict:
    """
    데이터셋의 기본 개요 리포트를 반환합니다.
    - shape, column 수, 메모리 사용량 포함
    """
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "memory_usage_mb": round(df.memory_usage(deep=True).sum() / 1024**2, 2),
        "dtypes": df.dtypes.to_dict()
    }


def missing_values_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    결측치 비율 요약을 반환합니다.
    """
    missing = df.isnull().sum()
    missing_percent = (missing / len(df)) * 100
    return pd.DataFrame({
        "missing_count": missing,
        "missing_percent": missing_percent
    }).sort_values(by="missing_percent", ascending=False)


def unique_values_summary(df: pd.DataFrame, top_n: int = 5) -> dict:
    """
    각 컬럼별 유니크 값 개수와 가장 많이 등장한 값 Top-N 요약을 반환합니다.
    """
    summary = {}
    for col in df.columns:
        summary[col] = {
            "unique_count": df[col].nunique(),
            "top_values": df[col].value_counts().head(top_n).to_dict()
        }
    return summary


def numeric_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    수치형 컬럼의 기초 통계치 요약 (mean, std, min, max, quartiles)
    """
    return df.describe(include=[float, int]).T


def categorical_summary(df: pd.DataFrame, max_categories: int = 10) -> dict:
    """
    범주형 컬럼 분포 요약
    """
    cat_cols = df.select_dtypes(include=["object", "category"]).columns
    summary = {}
    for col in cat_cols:
        summary[col] = df[col].value_counts(normalize=True).head(max_categories).to_dict()
    return summary


def correlation_summary(df: pd.DataFrame, method: str = "pearson") -> pd.DataFrame:
    """
    수치형 컬럼 간의 상관계수 요약
    """
    return df.corr(method=method)


def generate_full_report(df: pd.DataFrame) -> dict:
    """
    전체 EDA 요약 리포트 반환
    """
    return {
        "overview": dataset_overview(df),
        "missing_values": missing_values_summary(df),
        "unique_values": unique_values_summary(df),
        "numeric_summary": numeric_summary(df),
        "categorical_summary": categorical_summary(df),
        "correlations": correlation_summary(df)
    }
