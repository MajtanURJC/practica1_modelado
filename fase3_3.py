import pybullet as p
import pybullet_data
import argparse
import time
import time
import csv
import os

physicsClient = p.connect(p.GUI) 
p.setAdditionalSearchPath(pybullet_data.getDataPath()) #optionally
p.setGravity(0,0,-9.8)

planeId = p.loadURDF("plane.urdf")

startPos = [0,10,2]
startOrientation = p.getQuaternionFromEuler([0,0,-3.15])

rampId = p.loadURDF("base.urdf",startPos, startOrientation)

huskystartPos = [0,0,2]
huskystartOrientation = p.getQuaternionFromEuler([0,0,1.575])
huskyId = p.loadURDF("husky/husky.urdf",huskystartPos, huskystartOrientation)

platformstartPos = [0,20,2]
plataformstartOrientation = p.getQuaternionFromEuler([0,0,-3.15])
platformId = p.loadURDF("plataforma.urdf",platformstartPos, plataformstartOrientation)

fencestartPos = [-1.5,17,0.5]
fencestartOrientation = p.getQuaternionFromEuler([0,0,-1.575])
fenceId = p.loadURDF("fence.urdf",fencestartPos, fencestartOrientation,useFixedBase=True)


#Apply the same force to each tire

# See which are the joints of the husky
num_joints = p.getNumJoints(huskyId)
for i in range(num_joints):
    print(i, p.getJointInfo(huskyId, i)[1].decode('utf-8'), p.getJointInfo(huskyId, i)[2])

num_bar = p.getNumJoints(fenceId)
for i in range(num_bar):
    print(i, p.getJointInfo(fenceId, i)[1].decode('utf-8'), p.getJointInfo(fenceId, i)[2])


wheel_joints = [2,3,4,5]
target_velocity = 11.0
max_force = 25

data = []  
last_y = None
distance4step = 0.01

p.setRealTimeSimulation(1)

for wheel in wheel_joints:
    p.changeDynamics(
        huskyId, 
        wheel, 
        lateralFriction=0.93, 
        spinningFriction=0.005, 
        rollingFriction=0.003
    )

p.changeDynamics(
        fenceId, 
        0, 
        mass=5,
        localInertiaDiagonal=[6.66, 0, 6.66]
    )

try:
    while True:
        p.setJointMotorControlArray(
            huskyId,
            wheel_joints,
            p.VELOCITY_CONTROL,
            targetVelocities=[target_velocity]*len(wheel_joints),
            forces=[max_force]*len(wheel_joints)
        )

        pos, orn = p.getBasePositionAndOrientation(huskyId)
        vel, ang_vel = p.getBaseVelocity(huskyId)
        y_pos = pos[1]        
        y_vel = vel[1]        

        wheel_vels = [p.getJointState(huskyId, j)[1] for j in wheel_joints]


        if last_y is None or abs(y_pos - last_y) >= distance4step:
            data.append([
                time.time(),      
                y_pos,
                y_vel,
                wheel_vels,
                [max_force]*len(wheel_joints)
            ])
            last_y = y_pos

        if y_pos >= 20:
            print("Husky llegó al final. Guardando datos...")
            break

        time.sleep(1./240.)

except KeyboardInterrupt:
    p.disconnect() 

finally:

    filename = "p1_data_3.csv"
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["time", "y_position", "y_velocity"])  # solo numéricas
        for row in data:
            writer.writerow([row[0], row[1], row[2]])
    p.disconnect()