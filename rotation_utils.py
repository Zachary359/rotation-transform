#!/usr/bin/env python3
"""
旋转矩阵和四元数计算工具
四元数格式: [x, y, z, w]
"""

import numpy as np
from typing import Union, Tuple


def rotation_matrix_to_quaternion(R: np.ndarray) -> np.ndarray:
    """
    将旋转矩阵转换为四元数
    
    Args:
        R: 3x3旋转矩阵
        
    Returns:
        归一化的四元数 [x, y, z, w]
    """
    trace = np.trace(R)
    
    if trace > 0:
        s = 0.5 / np.sqrt(trace + 1.0)
        w = 0.25 / s
        x = (R[2, 1] - R[1, 2]) * s
        y = (R[0, 2] - R[2, 0]) * s
        z = (R[1, 0] - R[0, 1]) * s
    elif R[0, 0] > R[1, 1] and R[0, 0] > R[2, 2]:
        s = 2.0 * np.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2])
        w = (R[2, 1] - R[1, 2]) / s
        x = 0.25 * s
        y = (R[0, 1] + R[1, 0]) / s
        z = (R[0, 2] + R[2, 0]) / s
    elif R[1, 1] > R[2, 2]:
        s = 2.0 * np.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2])
        w = (R[0, 2] - R[2, 0]) / s
        x = (R[0, 1] + R[1, 0]) / s
        y = 0.25 * s
        z = (R[1, 2] + R[2, 1]) / s
    else:
        s = 2.0 * np.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1])
        w = (R[1, 0] - R[0, 1]) / s
        x = (R[0, 2] + R[2, 0]) / s
        y = (R[1, 2] + R[2, 1]) / s
        z = 0.25 * s
    
    q = np.array([x, y, z, w])
    return normalize_quaternion(q)


def quaternion_to_rotation_matrix(q: np.ndarray) -> np.ndarray:
    """
    将四元数转换为旋转矩阵
    
    Args:
        q: 四元数 [x, y, z, w]
        
    Returns:
        3x3旋转矩阵
    """
    x, y, z, w = q
    
    # 归一化四元数
    norm = np.sqrt(x*x + y*y + z*z + w*w)
    x, y, z, w = x/norm, y/norm, z/norm, w/norm
    
    R = np.array([
        [1 - 2*y*y - 2*z*z,     2*x*y - 2*w*z,         2*x*z + 2*w*y],
        [2*x*y + 2*w*z,         1 - 2*x*x - 2*z*z,     2*y*z - 2*w*x],
        [2*x*z - 2*w*y,         2*y*z + 2*w*x,         1 - 2*x*x - 2*y*y]
    ])
    
    return R


def euler_to_rotation_matrix(angles: np.ndarray, order: str = 'xyz') -> np.ndarray:
    """
    将欧拉角转换为旋转矩阵
    
    Args:
        angles: 欧拉角 [roll, pitch, yaw] (弧度)
        order: 旋转顺序
        
    Returns:
        3x3旋转矩阵
    """
    pass


def rotation_matrix_to_euler(R: np.ndarray, order: str = 'xyz') -> np.ndarray:
    """
    将旋转矩阵转换为欧拉角
    
    Args:
        R: 3x3旋转矩阵
        order: 旋转顺序
        
    Returns:
        欧拉角 [roll, pitch, yaw] (弧度)
    """
    pass


def quaternion_multiply(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    """
    四元数乘法
    
    Args:
        q1: 四元数1 [x, y, z, w]
        q2: 四元数2 [x, y, z, w]
        
    Returns:
        归一化的乘积四元数 [x, y, z, w]
    """
    x1, y1, z1, w1 = q1
    x2, y2, z2, w2 = q2
    
    w = w1*w2 - x1*x2 - y1*y2 - z1*z2
    x = w1*x2 + x1*w2 + y1*z2 - z1*y2
    y = w1*y2 - x1*z2 + y1*w2 + z1*x2
    z = w1*z2 + x1*y2 - y1*x2 + z1*w2
    
    q = np.array([x, y, z, w])
    return normalize_quaternion(q)


def quaternion_inverse(q: np.ndarray) -> np.ndarray:
    """
    计算四元数的逆
    
    Args:
        q: 四元数 [x, y, z, w]
        
    Returns:
        归一化的逆四元数 [x, y, z, w]
    """
    q_norm = normalize_quaternion(q)
    x, y, z, w = q_norm
    return np.array([-x, -y, -z, w])


def normalize_quaternion(q: np.ndarray) -> np.ndarray:
    """
    归一化四元数
    
    Args:
        q: 四元数 [x, y, z, w]
        
    Returns:
        归一化后的四元数
    """
    norm = np.sqrt(q[0]**2 + q[1]**2 + q[2]**2 + q[3]**2)
    return q / norm


def get_rotation_matrix_from_input() -> np.ndarray:
    """从用户输入获取旋转矩阵"""
    print("\n请输入3x3旋转矩阵（按行输入，每行3个数字，空格分隔）：")
    R = np.zeros((3, 3))
    for i in range(3):
        while True:
            try:
                row = input(f"第{i+1}行: ").strip().split()
                if len(row) != 3:
                    print("每行需要3个数字，请重新输入")
                    continue
                R[i] = [float(x) for x in row]
                break
            except ValueError:
                print("输入格式错误，请输入数字")
    return R


def get_quaternion_from_input() -> np.ndarray:
    """从用户输入获取四元数并归一化"""
    print("\n请输入四元数 [x, y, z, w]（空格分隔）：")
    while True:
        try:
            q = input("四元数: ").strip().split()
            if len(q) != 4:
                print("需要4个数字，请重新输入")
                continue
            q_array = np.array([float(x) for x in q])
            return normalize_quaternion(q_array)
        except ValueError:
            print("输入格式错误，请输入数字")


def display_pose(R: np.ndarray, q: np.ndarray):
    """显示姿态信息，确保四元数归一化"""
    q_normalized = normalize_quaternion(q)
    
    print("\n" + "="*50)
    print("当前姿态信息：")
    print("="*50)
    
    print("\n旋转矩阵 R:")
    print(R)
    
    print("\n四元数 [x, y, z, w]:")
    print(f"x = {q_normalized[0]:.6f}")
    print(f"y = {q_normalized[1]:.6f}")
    print(f"z = {q_normalized[2]:.6f}")
    print(f"w = {q_normalized[3]:.6f}")
    
    norm = np.sqrt(q_normalized[0]**2 + q_normalized[1]**2 + q_normalized[2]**2 + q_normalized[3]**2)
    print(f"\n四元数模长: {norm:.6f}")
    
    print(f"\n四元数数组: [{q_normalized[0]:.6f}, {q_normalized[1]:.6f}, {q_normalized[2]:.6f}, {q_normalized[3]:.6f}]")
    print("="*50)


def pose_transform(R_init: np.ndarray, q_init: np.ndarray):
    """位姿变换计算"""
    print("\n初始姿态（姿态1）：")
    display_pose(R_init, q_init)
    
    poses = [{"R": R_init, "q": q_init, "name": "姿态1"}]
    
    while True:
        add_more = input("\n是否继续添加姿态？(y/n): ").strip().lower()
        if add_more != 'y':
            break
        
        print("\n请选择姿态输入方式：")
        print("1. 旋转矩阵")
        print("2. 四元数")
        print("b. 返回")
        
        choice = input("\n请输入选择 (b/1/2): ").strip()
        
        if choice.lower() == 'b':
            break
        elif choice == '1':
            R = get_rotation_matrix_from_input()
            q = rotation_matrix_to_quaternion(R)
        elif choice == '2':
            q = get_quaternion_from_input()
            R = quaternion_to_rotation_matrix(q)
        else:
            print("无效选择")
            continue
        
        pose_num = len(poses) + 1
        pose_name = f"姿态{pose_num}"
        poses.append({"R": R, "q": q, "name": pose_name})
        display_pose(R, q)
        print(f"已添加: {pose_name}")
    
    if len(poses) < 2:
        print("\n至少需要2个姿态才能进行变换计算")
        return
    
    print(f"\n共输入 {len(poses)} 个姿态：")
    for pose in poses:
        print(f"  {pose['name']}")
    
    print("\n请输入姿态变换顺序（用逗号分隔，例如: 1,2,3）：")
    for pose in poses:
        print(f"  {pose['name']}")
    
    while True:
        order_input = input("\n变换顺序: ").strip()
        try:
            order_indices = [int(x.strip()) for x in order_input.split(',')]
            if all(1 <= idx <= len(poses) for idx in order_indices):
                break
            else:
                print(f"编号范围: 1-{len(poses)}，请重新输入")
        except ValueError:
            print("格式错误，请输入数字并用逗号分隔")
    
    print("\n变换顺序：")
    order_names = [f"姿态{idx}" for idx in order_indices]
    print(" -> ".join(order_names))
    
    R_result = np.eye(3)
    q_result = np.array([0.0, 0.0, 0.0, 1.0])
    
    for idx in order_indices:
        R_result = R_result @ poses[idx-1]["R"]
        q_result = quaternion_multiply(q_result, poses[idx-1]["q"])
    
    print("\n" + "="*50)
    print("变换计算结果：")
    print("="*50)
    display_pose(R_result, q_result)


def main():
    """主函数 - 交互式姿态输入"""
    print("旋转矩阵和四元数计算工具")
    print("-" * 30)
    
    while True:
        print("\n请选择计算类型：")
        print("1. 计算位姿变换")
        print("2. 计算姿态")
        print("3. 四元数与旋转矩阵互转")
        print("0. 退出")
        
        calc_type = input("\n请输入选择 (0/1/2/3): ").strip()
        
        if calc_type == '0':
            print("程序退出")
            break
        elif calc_type == '1':
            # 位姿变换 - 先询问初始姿态
            print("\n请输入初始姿态的描述方式：")
            print("1. 旋转矩阵")
            print("2. 四元数")
            print("b. 返回上一级")
            
            choice = input("\n请输入选择 (b/1/2): ").strip()
            
            if choice.lower() == 'b':
                continue
            elif choice == '1':
                R = get_rotation_matrix_from_input()
                q = rotation_matrix_to_quaternion(R)
                display_pose(R, q)
                pose_transform(R, q)
            elif choice == '2':
                q = get_quaternion_from_input()
                R = quaternion_to_rotation_matrix(q)
                display_pose(R, q)
                pose_transform(R, q)
            else:
                print("无效选择")
                
        elif calc_type == '2':
            # 计算姿态
            print("\n请选择旋转轴：")
            print("1. 绕X轴旋转")
            print("2. 绕Y轴旋转")
            print("3. 绕Z轴旋转")
            print("b. 返回上一级")
            
            axis_choice = input("\n请输入选择 (b/1/2/3): ").strip()
            
            if axis_choice.lower() == 'b':
                continue
            elif axis_choice in ['1', '2', '3']:
                axis_map = {'1': 'X', '2': 'Y', '3': 'Z'}
                axis = axis_map[axis_choice]
                
                while True:
                    try:
                        angle_deg = float(input(f"\n请输入绕{axis}轴旋转的角度（度）: ").strip())
                        break
                    except ValueError:
                        print("请输入有效数字")
                
                angle_rad = np.radians(angle_deg)
                
                if axis == 'X':
                    R = np.array([
                        [1, 0, 0],
                        [0, np.cos(angle_rad), -np.sin(angle_rad)],
                        [0, np.sin(angle_rad), np.cos(angle_rad)]
                    ])
                elif axis == 'Y':
                    R = np.array([
                        [np.cos(angle_rad), 0, np.sin(angle_rad)],
                        [0, 1, 0],
                        [-np.sin(angle_rad), 0, np.cos(angle_rad)]
                    ])
                else:  # Z
                    R = np.array([
                        [np.cos(angle_rad), -np.sin(angle_rad), 0],
                        [np.sin(angle_rad), np.cos(angle_rad), 0],
                        [0, 0, 1]
                    ])
                
                q = rotation_matrix_to_quaternion(R)
                print(f"\n绕{axis}轴旋转 {angle_deg}°")
                display_pose(R, q)
            else:
                print("无效选择")
                
        elif calc_type == '3':
            # 四元数与旋转矩阵互转
            print("\n请选择转换方向：")
            print("1. 旋转矩阵 -> 四元数")
            print("2. 四元数 -> 旋转矩阵")
            print("b. 返回上一级")
            
            convert_choice = input("\n请输入选择 (b/1/2): ").strip()
            
            if convert_choice.lower() == 'b':
                continue
            elif convert_choice == '1':
                R = get_rotation_matrix_from_input()
                q = rotation_matrix_to_quaternion(R)
                display_pose(R, q)
            elif convert_choice == '2':
                q = get_quaternion_from_input()
                R = quaternion_to_rotation_matrix(q)
                display_pose(R, q)
            else:
                print("无效选择")
        else:
            print("无效选择，请重新输入")


if __name__ == "__main__":
    main()