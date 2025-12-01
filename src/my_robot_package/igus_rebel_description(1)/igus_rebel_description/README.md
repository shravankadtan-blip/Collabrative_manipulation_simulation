# Igus Rebel Description: URDF and XACRO macros files

This package contains URDF and XACRO macro description configuration files for the Igus Rebel 6DOF robot.
The launch file allows the visualization of the robot in Rviz, without any control or simulation.
This package is used as a dependency of all packages that require the Igus Rebel robot description, for planning and control purposes.


## Description

This package includes also a launch file to visualize the Robot as it is.
- `igus_rebel.urdf.xacro`: this is the new version of the robot released by Commonplace Robotics. It is sub-millimeter accurate 
  but does not have any texture. This is the version that should be used for any tests with the real robot.
  It also has simplified meshes, meaning that it is faster to compute the collision checks for the robot.

## Package structure 

```yaml
igus_rebel_description
├── launch
│   ├── visualize.launch.py # Launch file to visualize the robot in Rviz
├── meshes
│   ├── igus_rebel # Folder containing the meshes for the robot
├── urdf
│   ├── end_effectors # Folder containing the XACRO macros for the gripper
│   │   ├── gripper.urdf # End effector urdf
│   │   ├── gripper.xacro # End effector xacro
│   ├── igus_rebel # Folder containing the XACRO macros for the robot
│   │   ├── igus_rebel.xacro # URDF macro with the description of the robot arm model and joints
│   │   ├── igus_rebel.urdf # URDF with the description of the robot arm model and joints
│   │   ├── igus_rebel_gripper.xacro # URDF with the description of the robot arm model, joints and gripper
│   │   ├── igus_rebel_merge.xacro # xacro mergeing robot with the gripper
│   │   ├── igus_rebel.esd_control.xacro # XACRO macro with the control interfaces definition for the robot arm
├── rviz # Folder containing the RVIZ configuration files for visualization
│   ├── rebel.rviz # RVIZ configuration file for the robot visualization
│   ├── riviz.rviz # RVIZ configuration file for the robot visualization
├── CMakeLists.txt
├── package.xml
```

## Usage

This package is mainly for visualization only and does not contain any control or simulation code. 
The robot can be visualized in Rviz.

```bash
$ ros2 launch igus_rebel_description visualize.launch.py
```

By clicking the Igus ReBeL inside the simulation, the joints will appear inside the joint position controller GUI, and it is possible to change their values.
