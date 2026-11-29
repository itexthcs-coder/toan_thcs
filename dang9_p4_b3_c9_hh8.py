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
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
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

def bt_dang9_p4_b3_c9_hh8(self):
    # Dạng 9: Hệ thức tổng bình phương hai đường trung tuyến trong tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc = random.choice([4, 6, 8, 10, 12, 14, 16, 18, 20])
        tong_bp = (5 * bc**2) // 4

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.8);\n'
            '\\coordinate (C) at (3.8,0);\n'
            '\\coordinate (M) at (1.9,0);\n'
            '\\coordinate (N) at (0,1.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M) (C)--(N);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[left] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ vuông tại $A$. Gọi $BM$ và $CN$ lần lượt là các đường trung tuyến xuất phát từ đỉnh $B$ và đỉnh $C$ ($M \\in AC$, $N \\in AB$).\\
a) Chứng minh rằng $4(BM^2 + CN^2) = 5BC^2$.\\
b) Biết độ dài cạnh huyền $BC = %s\\text{ cm}$. Hãy tính giá trị của biểu thức $BM^2 + CN^2$.'''
            % (bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $BM$ và $CN$ lần lượt là các đường trung tuyến của tam giác $ABC$ nên $M$ là trung điểm của $AC$ và $N$ là trung điểm của $AB$.\\
Suy ra $AM = \\dfrac{1}{2}AC$ và $AN = \\dfrac{1}{2}AB$.\\
- Áp dụng định lí Pythagore cho tam giác $ABM$ vuông tại $A$, ta có:\\
$BM^2 = AB^2 + AM^2 = AB^2 + \\left(\\dfrac{1}{2}AC\\right)^2 = AB^2 + \\dfrac{1}{4}AC^2$. (1)\\
- Áp dụng định lí Pythagore cho tam giác $ACN$ vuông tại $A$, ta có:\\
$CN^2 = AC^2 + AN^2 = AC^2 + \\left(\\dfrac{1}{2}AB\\right)^2 = AC^2 + \\dfrac{1}{4}AB^2$. (2)\\
Cộng vế theo vế của (1) và (2), ta được:\\
$BM^2 + CN^2 = \\left(AB^2 + \\dfrac{1}{4}AB^2\\right) + \\left(AC^2 + \\dfrac{1}{4}AC^2\\right) = \\dfrac{5}{4}(AB^2 + AC^2)$.\\
Mặt khác, theo định lí Pythagore trong tam giác $ABC$ vuông tại $A$, ta có $AB^2 + AC^2 = BC^2$.\\
Do đó $BM^2 + CN^2 = \\dfrac{5}{4}BC^2$, hay $4(BM^2 + CN^2) = 5BC^2$ (điều phải chứng minh).
\\item Thay $BC = %s\\text{ cm}$ vào hệ thức $BM^2 + CN^2 = \\dfrac{5}{4}BC^2$, ta được:\\
$BM^2 + CN^2 = \\dfrac{5}{4} \\cdot %s^2 = \\dfrac{5}{4} \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                bc, bc, bc**2, tong_bp
            )
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content


if __name__ == '__main__':
    print(bt_dang9_p4_b3_c9_hh8(None))
