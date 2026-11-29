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

def bt_dang2_p4_b3_c9_hh8(self):
    # Dạng 2: Hai tam giác vuông chung cạnh góc vuông - thiết lập phương trình tìm hình chiếu và đường cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn các tam giác có cạnh nguyên: (BC, AB, AC, BH, HC, AH)
        configs = [
            (21, 17, 10, 15, 6, 8),
            (14, 15, 13, 9, 5, 12),
            (25, 26, 17, 10, 15, 24),
            (28, 25, 17, 20, 8, 15),
            (30, 25, 25, 15, 15, 20),
            (40, 37, 13, 35, 5, 12)
        ]
        bc, ab, ac, bh, hc, ah = random.choice(configs)
        diff_sq = ab**2 - ac**2
        bc_sq = bc**2
        two_bc = 2 * bc

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (B) at (-2.4,0);\n'
            '\\coordinate (C) at (1.2,0);\n'
            '\\coordinate (A) at (0,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H);\n'
            '\\draw[line width=1pt] (0,0.25)--(-0.25,0.25)--(-0.25,0);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác nhọn $ABC$ có $BC = %s\\text{ cm}$, $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Kẻ đường cao $AH$ ($H \\in BC$). Đặt $HC = x\\text{ (cm)}$ với $0 < x < %s$.\\
a) Biểu diễn $AH^2$ theo $x$ bằng hai cách khác nhau dựa vào hai tam giác vuông $AHC$ và $AHB$.\\
b) Từ kết quả câu a, hãy tìm độ dài đoạn thẳng $HC$ và đường cao $AH$.'''
            % (bc, ab, ac, bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $H$ nằm trên đoạn thẳng $BC$ và $HC = x\\text{ (cm)}$ nên $HB = BC - HC = %s - x\\text{ (cm)}$.\\
- Áp dụng định lí Pythagore cho tam giác $AHC$ vuông tại $H$, ta có:\\
$AH^2 = AC^2 - HC^2 = %s^2 - x^2 = %s - x^2$. (1)\\
- Áp dụng định lí Pythagore cho tam giác $AHB$ vuông tại $H$, ta có:\\
$AH^2 = AB^2 - HB^2 = %s^2 - (%s - x)^2 = %s - (%s - %sx + x^2) = %s + %sx - x^2$. (2)
\\item Từ (1) và (2) suy ra:\\
$%s - x^2 = %s + %sx - x^2$\\
$%sx = %s - (%s) = %s$\\
$x = \\dfrac{%s}{%s} = %s$.\\
Vậy $HC = %s\\text{ cm}$.\\
Thay $x = %s$ vào (1), ta được:\\
$AH^2 = %s - %s^2 = %s - %s = %s$.\\
Do đó $AH = %s\\text{ cm}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                bc,
                ac, ac**2,
                ab, bc, ab**2, bc_sq, two_bc, ab**2 - bc_sq, two_bc,
                ac**2, ab**2 - bc_sq, two_bc,
                two_bc, ac**2, ab**2 - bc_sq, diff_sq + bc_sq,
                diff_sq + bc_sq, two_bc, hc,
                hc,
                hc,
                ac**2, hc, ac**2, hc**2, ah**2,
                ah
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
    print(bt_dang2_p4_b3_c9_hh8(None))
