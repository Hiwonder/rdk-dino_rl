"""RDK_Dino 各任务共用的 MuJoCo Warp 接触缓冲下限。

Dino 的触地碰撞体由 132 个凸包组成，倒地或自碰撞时每个环境平均需要 50 多个
宽相接触，窄相接触更多。模板沿用的 nconmax=35 / 50 会溢出。溢出的接触被直接
丢弃，机器人随即穿地、速度发散，奖励负向爆炸，最终以 actor NaN 终止训练。
这里只扩大缓冲，不改变物理参数和奖励。已经配置得更大的任务保持原值。
"""

from __future__ import annotations

# RTX 5080 上 4096 并行实测：各任务平均每环境最多约 61 个接触，100 时已无溢出；但 16 个
# 环境的小规模训练分摊不开峰值，曾需要 120。nconmax 每加 1 约多占 56 MB 显存，不宜随意放大。
MIN_SIM_NCONMAX = 120
MIN_CONTACT_SENSOR_MAXMATCH = 128


def ensure_contact_budget(cfg) -> None:
    """将 ``cfg.sim`` 的接触缓冲提高到 Dino 碰撞模型所需的下限。"""
    cfg.sim.nconmax = max(cfg.sim.nconmax or 0, MIN_SIM_NCONMAX)
    cfg.sim.contact_sensor_maxmatch = max(
        cfg.sim.contact_sensor_maxmatch, MIN_CONTACT_SENSOR_MAXMATCH
    )
