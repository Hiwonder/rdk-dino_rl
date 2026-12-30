"""所有已注册的 RDK_Dino 任务都必须满足接触缓冲下限，防止溢出引发 NaN。"""

import pytest
from mjlab.tasks.registry import list_tasks, load_env_cfg

import mjlab_microduck.rdk_dino.tasks  # noqa: F401
from mjlab_microduck.rdk_dino.tasks.contact_budget import (
    MIN_CONTACT_SENSOR_MAXMATCH,
    MIN_SIM_NCONMAX,
)

TASKS = [name for name in list_tasks() if name.endswith("-RDK_Dino")]


def test_rdk_dino_tasks_are_registered():
    assert "Mjlab-StandUp-Flat-RDK_Dino" in TASKS
    assert "Mjlab-Velocity-Flat-RDK_Dino" in TASKS


@pytest.mark.parametrize("play", (False, True))
@pytest.mark.parametrize("task_id", TASKS)
def test_registered_tasks_have_enough_contact_capacity(task_id, play):
    sim = load_env_cfg(task_id, play=play).sim
    assert sim.nconmax >= MIN_SIM_NCONMAX
    assert sim.contact_sensor_maxmatch >= MIN_CONTACT_SENSOR_MAXMATCH
