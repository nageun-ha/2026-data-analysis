"""프로젝트 공통 설정: 지표 코드, 연도, 경로, 상수, 그래프 스타일."""
from pathlib import Path
import platform

# ── 경로 ─────────────────────────────────────────────
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"
for _p in (RAW, PROCESSED, FIGURES, RESULTS):
    _p.mkdir(parents=True, exist_ok=True)

# ── 상수 ─────────────────────────────────────────────
RANDOM_STATE = 42
N_BOOT = 5000
YEARS = list(range(2000, 2025))
WGI_YEARS = [1998] + YEARS          # 2000년 값이 없을 때 1998·2002 평균을 쓰기 위해 1998년 포함
BASE_YEARS = [2000, 2001, 2002]     # 기준 시점
CREDIT_YEARS = list(range(2015, 2025))
MIN_CREDIT_OBS = 6                  # 종속변수 평균에 필요한 최소 관측 연도 수
WINSOR_UPPER = 0.95                 # 상위 5% 윈저화
WINSOR_COLS = ["credit_avg", "resource_2000", "credit_2000"]
MIN_SAMPLE = 100

# ── 지표 코드 ────────────────────────────────────────
WDI = {                              # db=2
    "FS.AST.PRVT.GD.ZS": "credit",
    "NY.GDP.TOTL.RT.ZS": "resource",
    "NY.GDP.PCAP.KD": "gdppc",
    "NY.GDP.MKTP.KD": "gdp",
    "NV.AGR.TOTL.ZS": "agr",
    "NV.IND.MANF.ZS": "manuf",
    "NV.SRV.TOTL.ZS": "serv",
}
# WGI는 World Bank API에서 코드가 RL.EST → GOV_WGI_RL.EST 로 바뀌었다 (지표 정의는 동일).
WGI = {                              # db=3
    "GOV_WGI_RL.EST": "rule_law",
    "GOV_WGI_RQ.EST": "reg_quality",
}

LABELS = {
    "credit_avg": "민간신용/GDP, 2015–2024 평균 (%)",
    "resource_2000": "천연자원 지대/GDP, 2000–2002 평균 (%)",
    "ln_gdppc_2000": "ln(1인당 GDP), 2000–2002",
    "rule_law_2000": "법치 (2000)",
    "reg_quality_2000": "규제의 질 (2000)",
    "institution_2000": "제도 평균 (2000)",
    "credit_2000": "민간신용/GDP, 2000–2002 평균 (%)",
    "ln_gdp_2000": "ln(GDP), 2000",
    "agr_2000": "농업 비중 (%)",
    "manuf_2000": "제조업 비중 (%)",
    "serv_2000": "서비스업 비중 (%)",
}

# ── 그래프 ───────────────────────────────────────────
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
MARKERS = ["o", "s", "^", "D", "v", "P"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"


def setup_plot():
    """운영체제에 맞는 한글 폰트와 공통 스타일을 적용한다."""
    import matplotlib.pyplot as plt
    font = {"Darwin": "AppleGothic", "Windows": "Malgun Gothic"}.get(platform.system(), "NanumGothic")
    plt.rcParams.update({
        "font.family": font, "axes.unicode_minus": False,
        "figure.dpi": 100, "savefig.dpi": 200, "savefig.bbox": "tight",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": AXIS, "axes.grid": True, "axes.axisbelow": True,
        "grid.color": GRID, "grid.linewidth": 0.8,
        "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK2,
        "axes.titlecolor": INK, "text.color": INK, "axes.titleweight": "bold",
        "legend.frameon": False, "lines.linewidth": 2,
    })
    return font


def save_fig(fig, name):
    """figures/ 폴더에 PNG로 저장한다."""
    path = FIGURES / name
    fig.savefig(path)
    print("그림 저장:", path.relative_to(ROOT).as_posix())
