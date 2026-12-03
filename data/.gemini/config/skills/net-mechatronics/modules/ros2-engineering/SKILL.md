---
name: ros2-engineering
description: "Production-grade ROS2 (Humble, Iron, Jazzy, Rolling) and robotics software architecture skill covering rclpy/rclcpp nodes, colcon/ament builds, DDS QoS profiles, lifecycle nodes, TF2, Nav2, MoveIt2, micro-ROS, behavior trees, safety watchdogs, and sim-to-real patterns."
risk: none
source: "arpitg1304/robotics-agent-skills (Apache-2.0)"
date_added: '2026-12-03'
---

# ROS2 & Robotics Software Engineering (`ros2-engineering`)

Production-grade guidance for building deterministic, testable, and safety-aware ROS2 robotics software across Humble, Iron, Jazzy, and Rolling distributions.

## When to Use This Skill
- Creating ROS2 workspaces (`colcon`), `ament_cmake` / `ament_python` packages, `package.xml`, `CMakeLists.txt`, and Python launch files.
- Writing `rclpy` / `rclcpp` nodes, composable components, Lifecycle (managed) nodes, custom `.msg`/`.srv`/`.action` interfaces, and parameter validation.
- Configuring DDS middleware (CycloneDDS / FastDDS), QoS compatibility (`RELIABLE` vs `BEST_EFFORT`, `TRANSIENT_LOCAL`), TF2 trees, Nav2, MoveIt2, or micro-ROS.
- Designing robot system architectures: perception → planning → control pipelines, Behavior Trees vs FSMs, Hardware Abstraction Layers (HAL), safety watchdogs, heartbeats, E-Stop failsafes, and sim-to-real deployment.

## Non-Negotiable ROS2 Engineering Rules
1. **QoS Compatibility First:** Sensor topics (`LaserScan`, `Image`, `Imu`) use `SensorDataQoS` (`BEST_EFFORT`, `VOLATILE`); latched maps/static transforms use `TRANSIENT_LOCAL` + `RELIABLE`. Never leave QoS mismatched between publisher and subscriber.
2. **Lifecycle & Safety Watchdogs:** Safety-critical actuators and hardware drivers must use `LifecycleNode` (`unconfigured → inactive → active`) and command-velocity timeout watchdogs that zero velocity (`cmd_vel = 0`) if upstream commands stall.
3. **Never Block Executor Callbacks:** Avoid `time.sleep()` or long blocking I/O inside subscription/timer callbacks; use `ReentrantCallbackGroup` + `MultiThreadedExecutor` or ROS2 Actions with feedback and cancellation.
4. **Deterministic Frames & Time:** Always use `node.get_clock().now()` (supports `use_sim_time`) instead of wall clock `time.time()`, and follow REP-103 (SI units, ENU/FLU right-handed) and REP-105 (`map → odom → base_link`).
5. **Windows Note:** ROS2 runtime/simulation (`colcon`, Gazebo, Nav2) runs natively on Linux — on Windows hosts, run inside **WSL2 (Ubuntu)** or generate validated cross-platform source/Docker workspaces.

## Deep References (Progressive Disclosure)
- **Full ROS2 Development Playbook** (994 lines — rclpy/rclcpp templates, launch files, DDS tuning, Nav2, MoveIt2, micro-ROS, CI/CD, colcon troubleshooting): read [`references/ros2-full-guide.md`](references/ros2-full-guide.md).
- **Robotics Architecture & Design Patterns** (609 lines — layered stack, Behavior Trees, FSM, sensor fusion, HAL, safety watchdogs, fleet & sim-to-real): read [`references/robotics-design-patterns.md`](references/robotics-design-patterns.md).
