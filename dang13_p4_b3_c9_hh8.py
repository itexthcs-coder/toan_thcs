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

def bt_dang13_p4_b3_c9_hh8(self):
    # Dạng 13: Vận dụng định lí Pythagore trên mặt phẳng tọa độ Oxy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Tạo tam giác ABC vuông cân tại B bằng phép quay vectơ AB = (dx, dy) -> BC = (dy, -dx)
        xA = random.randint(-3, 2)
        yA = random.randint(-2, 3)
        pairs_d = [(3, 4), (4, 3), (2, 5), (5, 2), (1, 4), (4, 1)]
        dx, dy = random.choice(pairs_d)
        xB = xA + dx
        yB = yA + dy
        xC = xB + dy
        yC = yB - dx
        len_sq = dx**2 + dy**2
        ac_sq = 2 * len_sq

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2,3);\n'
            '\\coordinate (C) at (5,1);\n'
            '\\coordinate (H) at (2,0);\n'
            '\\coordinate (K) at (5,3);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(H)--(B)--(K)--(C);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Trên mặt phẳng tọa độ $Oxy$, cho ba điểm $A(%s; %s)$, $B(%s; %s)$ và $C(%s; %s)$.\\
a) Bằng cách dựng các tam giác vuông có cạnh huyền lần lượt là $AB$, $BC$, $AC$, hãy tính độ dài $AB^2$, $BC^2$ và $AC^2$.\\
b) Chứng minh rằng tam giác $ABC$ là tam giác vuông cân tại $B$.'''
            % (xA, yA, xB, yB, xC, yC)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Trên mặt phẳng tọa độ $Oxy$, áp dụng định lí Pythagore cho các tam giác vuông tạo bởi hình chiếu của các đoạn thẳng lên hai trục tọa độ, ta có:\\
- Khoảng cách từ $A(%s; %s)$ đến $B(%s; %s)$:\\
$AB^2 = (x_B - x_A)^2 + (y_B - y_A)^2 = (%s - (%s))^2 + (%s - (%s))^2 = %s^2 + %s^2 = %s + %s = %s$.\\
- Khoảng cách từ $B(%s; %s)$ đến $C(%s; %s)$:\\
$BC^2 = (x_C - x_B)^2 + (y_C - y_B)^2 = (%s - (%s))^2 + (%s - (%s))^2 = %s^2 + (%s)^2 = %s + %s = %s$.\\
- Khoảng cách từ $A(%s; %s)$ đến $C(%s; %s)$:\\
$AC^2 = (x_C - x_A)^2 + (y_C - y_A)^2 = (%s - (%s))^2 + (%s - (%s))^2 = %s^2 + (%s)^2 = %s + %s = %s$.
\\item Từ kết quả câu a, ta thấy:\\
- $AB^2 = BC^2 = %s \\Rightarrow AB = BC$ nên tam giác $ABC$ cân tại $B$.\\
- $AB^2 + BC^2 = %s + %s = %s = AC^2$. Theo định lí Pythagore đảo, tam giác $ABC$ vuông tại $B$.\\
Vậy tam giác $ABC$ là tam giác vuông cân tại $B$ (điều phải chứng minh).
\\end{enumEX}'''
            % (
                hinh_ve,
                xA, yA, xB, yB, xB, xA, yB, yA, dx, dy, dx**2, dy**2, len_sq,
                xB, yB, xC, yC, xC, xB, yC, yB, dy, -dx, dy**2, dx**2, len_sq,
                xA, yA, xC, yC, xC, xA, yC, yA, dx + dy, dy - dx, (dx + dy)**2, (dy - dx)**2, ac_sq,
                len_sq,
                len_sq, len_sq, ac_sq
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
    print(bt_dang13_p4_b3_c9_hh8(None))
