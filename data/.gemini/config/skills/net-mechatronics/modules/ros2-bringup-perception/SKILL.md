---
name: ros2-bringup-perception
description: "Hands-on ROS2 robot hardware bringup (URDF/Xacro, ros2_control, TF2, sensor drivers), perception pipelines (LiDAR, RGB-D cameras, SLAM, sensor fusion/EKF, OpenCV/PCL), and automated simulation/hardware testing."
risk: none
source: "arpitg1304/robotics-agent-skills (Apache-2.0)"
date_added: '2026-12-03'
---

# ROS2 Robot Bringup, Perception & Testing (`ros2-bringup-perception`)

Companion to `ros2-engineering` focused on bringing physical & simulated robots online: URDF/Xacro, `ros2_control`, LiDAR/camera perception, SLAM/EKF localization, and automated test suites.

## When to Use This Skill
- Writing URDF/Xacro robot descriptions, inertial tensors, `ros2_control` hardware interfaces, joint limits, and multi-stage bringup launch files.
- Building sensor pipelines: 2D/3D LiDAR drivers, RGB-D depth cameras, IMU calibration, `robot_localization` EKF/UKF fusion, SLAM Toolbox, and object detection/point-cloud filtering.
- Setting up deterministic `launch_testing`, rosbag replay tests, Gazebo headless CI, and pre-flight hardware self-tests.

## Reference Playbooks (Load On Demand)

| Domain | Reference Guide |
|---|---|
| **Robot Bringup** (URDF/Xacro, `ros2_control`, TF2, hardware safety & diagnostics) | [`references/robot-bringup.md`](references/robot-bringup.md) |
| **Robot Perception** (LiDAR, RGB-D, camera calibration, SLAM, EKF/UKF sensor fusion) | [`references/robot-perception.md`](references/robot-perception.md) |
| **Robotics Testing** (`pytest`/`gtest`, `launch_testing`, rosbag regression, simulation CI) | [`references/robotics-testing.md`](references/robotics-testing.md) |

## Hardware Safety Gates
- Validate URDF with `check_urdf` and TF tree connectivity (`view_frames`) before powering actuators.
- Always configure velocity/effort limits and hardware watchdog timeouts in `ros2_control` YAML before first drive test.
