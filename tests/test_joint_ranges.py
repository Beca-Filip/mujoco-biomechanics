from pathlib import Path

import mujoco
import numpy as np
import pytest

from mujoco_biomechanics.generate_human_model import generate_human_model


@pytest.mark.xfail(strict=True, reason="right_hip_y is not mirrored (issue 10)")
@pytest.mark.parametrize("sex", ["male", "female"])
def test_bilateral_x_y_joint_ranges_are_mirrored(tmp_path: Path, sex: str) -> None:
    model = mujoco.MjModel.from_xml_path(
        generate_human_model(filename=tmp_path / "model.xml", mass=75.0, height=1.75, sex=sex)
    )
    names = [model.joint(i).name for i in range(model.njnt)]
    left = [n for n in names if n.startswith("left_") and n[-2:] in ("_x", "_y")]
    assert len(left) == 6  # hip x/y, ankle y, shoulder x/y, wrist y

    for name in left:
        left_range = model.joint(name).range
        right_range = model.joint("right_" + name.removeprefix("left_")).range
        np.testing.assert_allclose(right_range, -left_range[::-1], err_msg=name)
