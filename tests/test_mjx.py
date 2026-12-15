from pathlib import Path

import mujoco
import pytest

from mujoco_biomechanics.generate_human_model import generate_human_model

mjx = pytest.importorskip("mujoco.mjx")


@pytest.mark.parametrize("sex", ["male", "female"])
def test_generated_model_is_mjx_safe(tmp_path: Path, sex: str) -> None:
    output = generate_human_model(filename=tmp_path / f"{sex}_model.xml", mass=85.0, height=1.86, sex=sex)
    mjx.put_model(mujoco.MjModel.from_xml_path(output))
