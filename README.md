# Dronex Isaac Sim ROS 2 Workspace

This checkout is arranged as a ROS 2 workspace at the repository root. The main goal is to launch Isaac Sim warehouse scenarios for Dronex/Pegasus drone work, then bridge simulated stereo camera and IMU streams into ROS 2 for VIO experiments.

## Packages

| Package | Purpose |
| --- | --- |
| `dronex_bringup` | Dronex launch files, including the Isaac Sim warehouse launch. |
| `isaacsim` | ROS 2 wrapper that starts Isaac Sim with the ROS 2 bridge enabled. |
| `isaac_openvins_bridge` | Launch/config helpers for routing Isaac Sim stereo and IMU topics into OpenVINS. |
| `isaac_ros2_messages` | Isaac Sim ROS 2 service definitions. |
| `custom_message` | Sample custom ROS 2 message package. |
| `isaac_tutorials` | NVIDIA Isaac Sim ROS 2 tutorial scripts and RViz configs. |
| `cmdvel_to_ackermann` | Converts `geometry_msgs/Twist` commands to `ackermann_msgs/AckermannDriveStamped`. |

## Setup

Install and source ROS 2 first. This workspace has been tested as a Humble-style layout.

```bash
source /opt/ros/humble/setup.bash
```

Install common build tools and dependencies:

```bash
sudo apt install python3-rosdep build-essential python3-colcon-common-extensions
rosdep update
rosdep install --from-paths src --ignore-src -r -y
```

Build from the repository root:

```bash
colcon build
source install/local_setup.bash
```

## Warehouse Launch

After building and sourcing the workspace:

```bash
ros2 launch dronex_bringup warehouse_simulation.py
```

The launch defaults to Isaac Sim 5.1, uses `/home/skywarrior/Apps/isaac-sim-standalone` as the Isaac Sim install root, and opens NVIDIA's Simple Warehouse USD. If Isaac Sim moves, override the install root:

```bash
ros2 launch dronex_bringup warehouse_simulation.py install_path:=/path/to/isaac-sim-root
```

By default the launch uses `isaacsim/apps/dronex_warehouse_isaacsim_5_1.kit`, a lighter Isaac Sim 5.1 app profile that avoids directly loading the deprecated `omni.isaac.*` compatibility UI/example extensions from NVIDIA's stock full app. To use the stock full Isaac Sim app instead, pass an empty app config:

```bash
ros2 launch dronex_bringup warehouse_simulation.py app_config:=
```

You can pass a Pegasus standalone script instead:

```bash
ros2 launch dronex_bringup warehouse_simulation.py standalone:=/abs/path/pegasus_warehouse_iris.py
```

If the ROS 2 bridge fails to load after sourcing `/opt/ros/humble/setup.bash`, try using the system ROS libraries instead of Isaac Sim's bundled ROS libraries:

```bash
ros2 launch dronex_bringup warehouse_simulation.py use_internal_libs:=false
```

## OpenVINS Bridge

`isaac_openvins_bridge` expects OpenVINS' `ov_msckf` package to already be installed, built in another sourced overlay, or added to this workspace. There is no standard `rosdep` key for `ov_msckf`, so it is documented here instead of declared as an automatic rosdep dependency.

Before launching VIO, replace `src/isaac_openvins_bridge/config/isaac_sensor.yaml` with a calibrated OpenVINS config, or pass a config explicitly:

```bash
ros2 launch isaac_openvins_bridge bridge.launch.py config_path:=/abs/path/openvins.yaml
```

Expected Isaac Sim topics for the bridge are:

```text
/sim/imu
/sim/left/image
/sim/right/image
/sim/left/camera_info
/sim/right/camera_info
```
