# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang13_p4_b1_c6_ds7(self):
    # Dạng 13: Bài toán phối hợp hai tỉ lệ thức có chung thành phần
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.choice([2, 3, 4, 5])
            b1 = random.choice([3, 4, 5, 7])
            b2 = random.choice([2, 3, 4, 5, 6])
            c = random.choice([3, 5, 7, 8, 9])
            if math.gcd(a, b1) == 1 and math.gcd(b2, c) == 1 and b1 != b2:
                break
                
        b_chung = math.lcm(b1, b2)
        m1 = b_chung // b1
        m2 = b_chung // b2
        
        a_moi = a * m1
        c_moi = c * m2
        
        k = random.choice([2, 3, 4, 5])
        x_val = a_moi * k
        y_val = b_chung * k
        z_val = c_moi * k
        tong = x_val + z_val

        noidungcauhoi = ('''Tìm ba số hữu tỉ $x, y, z$ biết rằng $\\frac{x}{y} = \\frac{%s}{%s}$, $\\frac{y}{z} = \\frac{%s}{%s}$ và $x + z = %s$.'''
                         % (a, b1, b2, c, tong))

        loigiai = ('''Ta biến đổi hai tỉ lệ thức đã cho để làm xuất hiện thành phần $y$ có cùng mẫu số (hoặc cùng giá trị tỉ lệ):\\*
Ta có $\\text{BCNN}(%s, %s) = %s$.\\*
- Từ $\\frac{x}{y} = \\frac{%s}{%s} = \\frac{%s \\cdot %s}{%s \\cdot %s} = \\frac{%s}{%s} \\Rightarrow \\frac{x}{%s} = \\frac{y}{%s}$ \\quad (1).\\*
- Từ $\\frac{y}{z} = \\frac{%s}{%s} = \\frac{%s \\cdot %s}{%s \\cdot %s} = \\frac{%s}{%s} \\Rightarrow \\frac{y}{%s} = \\frac{z}{%s}$ \\quad (2).\\*
Từ (1) và (2) suy ra: $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$.\\*
Đặt $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = k$, suy ra $x = %sk$; $y = %sk$; $z = %sk$.\\*
Thay vào điều kiện $x + z = %s$, ta được:\\*
$%sk + %sk = %s \\Rightarrow %sk = %s \\Rightarrow k = %s$.\\*
Từ đó tìm được: $x = %s \\cdot %s = %s$; $y = %s \\cdot %s = %s$; $z = %s \\cdot %s = %s$.\\*
Vậy ba số cần tìm là $x = %s$; $y = %s$; $z = %s$.'''
                   % (b1, b2, b_chung,
                      a, b1, a, m1, b1, m1, a_moi, b_chung, a_moi, b_chung,
                      b2, c, b2, m2, c, m2, b_chung, c_moi, b_chung, c_moi,
                      a_moi, b_chung, c_moi,
                      a_moi, b_chung, c_moi, a_moi, b_chung, c_moi,
                      tong,
                      a_moi, c_moi, tong, a_moi + c_moi, tong, k,
                      a_moi, k, x_val, b_chung, k, y_val, c_moi, k, z_val,
                      x_val, y_val, z_val))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
