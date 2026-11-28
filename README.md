# ROS 2 Robot Status Monitoring System

## Project Overview

This project implements a basic robot status monitoring system using ROS 2 Humble and Python.

It simulates a robot that continuously publishes its status information and a monitoring node that receives the information and detects abnormal conditions.

## Objectives

- Understand ROS 2 nodes, publishers, subscribers and topics.
- Implement communication between ROS 2 nodes.
- Monitor robot battery level and speed.
- Generate warnings and alerts based on robot status.

## Technologies Used

- Ubuntu 22.04 LTS
- ROS 2 Humble
- Python 3
- rclpy
- std_msgs
- Colcon

## Project Architecture

```text
Robot Status Publisher
          |
          v
   /robot_1/status
          |
          v
Robot Status Subscriber
          |
     +----+----+
     |         |
Battery Check  Speed Check
     |         |
Low Battery  High Speed
 Warning       Alert
```

## Publisher

File: `robot_status_publisher.py`

The publisher:
- Publishes to `/robot_1/status` every second.
- Starts battery at 100%.
- Decreases battery by 2 per message.
- Resets battery when it reaches zero.
- Generates random speed between 0.0 and 2.0 m/s.
- Determines whether the robot is moving or idle.

## Subscriber

File: `robot_status_subscriber.py`

The subscriber:
- Receives robot status messages.
- Displays received information.
- Generates a warning when battery is below 20%.
- Generates an alert when speed exceeds 1.5 m/s.

## Build Instructions

```bash
source /opt/ros/humble/setup.bash
cd ~/fleet_ws
colcon build
source install/setup.bash
```

## Run Instructions

Terminal 1:

```bash
source /opt/ros/humble/setup.bash
source ~/fleet_ws/install/setup.bash
ros2 run fleet_basics robot_status_publisher
```

Terminal 2:

```bash
source /opt/ros/humble/setup.bash
source ~/fleet_ws/install/setup.bash
ros2 run fleet_basics robot_status_subscriber
```

## Verification Commands

```bash
ros2 node list
ros2 topic list
ros2 topic info /robot_1/status
ros2 topic hz /robot_1/status
ros2 topic echo /robot_1/status
```

## Screenshots

See `docs/screenshots/` for practical implementation evidence.

## Learning Outcomes

- Ubuntu and ROS 2 setup.
- ROS 2 node development using Python.
- Publisher and subscriber communication.
- Topic inspection and monitoring.
- Package creation and workspace building.
- Robot status monitoring and alert generation.
