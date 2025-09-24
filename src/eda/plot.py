"""
EDA 시각화 모듈
- 단일 변수 분포, 이상치(Boxplot), 상관관계(Heatmap)
- 시계열 추세, 카테고리별 비교, 산점도 등
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import List, Optional

sns.set_style("whitegrid")


def plot_time_series(df: pd.DataFrame, x: str, y: str, title: str = ""):
    """시계열 데이터 라인플롯"""
    if x not in df.columns or y not in df.columns:
        raise ValueError(f"Columns {x}, {y} not found in DataFrame")
    plt.figure(figsize=(15, 6))
    sns.lineplot(data=df, x=x, y=y)
    plt.title(title or f"{y} over {x}")
    plt.show()


def plot_distribution(df: pd.DataFrame, column: str, bins: int = 30):
    """단일 변수 분포"""
    if column not in df.columns:
        raise ValueError(f"Column {column} not found in DataFrame")
    plt.figure(figsize=(10, 5))
    sns.histplot(df[column].dropna(), bins=bins, kde=True)
    plt.title(f"Distribution of {column}")
    plt.show()


def plot_boxplot(df: pd.DataFrame, column: str, by: Optional[str] = None):
    """이상치 확인용 Boxplot"""
    if column not in df.columns:
        raise ValueError(f"Column {column} not found in DataFrame")
    plt.figure(figsize=(10, 5))
    if by and by in df.columns:
        sns.boxplot(data=df, x=by, y=column)
        plt.title(f"Boxplot of {column} by {by}")
    else:
        sns.boxplot(data=df[column].dropna())
        plt.title(f"Boxplot of {column}")
    plt.show()


def plot_correlation_heatmap(df: pd.DataFrame, cols: Optional[List[str]] = None):
    """상관계수 히트맵"""
    data = df[cols] if cols else df.select_dtypes(include=["number"])
    corr = data.corr()
    plt.figure(figsize=(12, 8))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar=True)
    plt.title("Correlation Heatmap")
    plt.show()


def plot_scatter(df: pd.DataFrame, x: str, y: str, hue: Optional[str] = None):
    """산점도"""
    if x not in df.columns or y not in df.columns:
        raise ValueError(f"Columns {x}, {y} not found in DataFrame")
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x=x, y=y, hue=hue)
    plt.title(f"Scatter plot: {x} vs {y}")
    plt.show()


def plot_category_means(df: pd.DataFrame, category: str, value: str):
    """카테고리별 평균 비교"""
    if category not in df.columns or value not in df.columns:
        raise ValueError(f"Columns {category}, {value} not found in DataFrame")
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df, x=category, y=value, estimator="mean", ci=None)
    plt.title(f"Mean {value} by {category}")
    plt.xticks(rotation=45)
    plt.show()
