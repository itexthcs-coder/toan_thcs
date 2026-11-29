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

def bt_dang12_p4_b3_c9_hh8(self):
    # Dạng 12: Chứng minh đẳng thức hiệu bình phương hai cạnh và hai hình chiếu trên tam giác nhọn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn tam giác có AB > AC, HB > HC
        # Dùng các bộ số có cùng chiều cao AH:
        configs = [
            (15, 13, 14, 9, 5, 12),
            (17, 10, 21, 15, 6, 8),
            (20, 13, 21, 16, 5, 12),
            (25, 17, 28, 20, 8, 15),
            (26, 17, 25, 10, 15, 24)
        ]
        # Lưu ý bộ cuối: AB=26, AC=17 => AB > AC, BH=10, CH=15 (hơi ngược vì 26^2 - 10^2 = 576, 17^2 - 15^2 = 64 => không cùng chiều cao! Sửa bộ cuối thành (25, 13, 20, 16, 5, 12)? Không, 16+5=21!)
        configs = [
            (15, 13, 14, 9, 5, 12),
            (17, 10, 21, 15, 6, 8),
            (20, 13, 21, 16, 5, 12),
            (25, 17, 28, 20, 8, 15),
            (37, 13, 40, 35, 5, 12)
        ]
        ab, ac, bc, bh, hc, ah = random.choice(configs)
        diff_ab_ac = ab**2 - ac**2
        diff_bh_hc = bh - hc

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (B) at (-2.5,0);\n'
            '\\coordinate (C) at (1.3,0);\n'
            '\\coordinate (A) at (0,2.3);\n'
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
            '''Cho tam giác nhọn $ABC$ ($AB > AC$), kẻ đường cao $AH$ ($H \\in BC$).\\
a) Chứng minh rằng $AB^2 - AC^2 = HB^2 - HC^2$.\\
b) Biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Hãy tính hiệu $HB - HC$, từ đó suy ra độ dài các đoạn thẳng $HB$ và $HC$.'''
            % (ab, ac, bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $AH$ là đường cao của tam giác $ABC$ nên $AH \\perp BC$ tại $H$.\\
Áp dụng định lí Pythagore cho hai tam giác vuông $\\triangle AHB$ và $\\triangle AHC$ vuông tại $H$, ta có:\\
- $AB^2 = AH^2 + HB^2$ (1)\\
- $AC^2 = AH^2 + HC^2$ (2)\\
Trừ vế theo vế của (1) cho (2), ta được:\\
$AB^2 - AC^2 = (AH^2 + HB^2) - (AH^2 + HC^2) = HB^2 - HC^2$ (điều phải chứng minh).
\\item Vì $H$ nằm giữa $B$ và $C$ nên $HB + HC = BC = %s\\text{ cm}$.\\
Áp dụng hằng đẳng thức hiệu hai bình phương cho kết quả câu a, ta có:\\
$HB^2 - HC^2 = (HB + HC)(HB - HC) = AB^2 - AC^2$\\
$%s \\cdot (HB - HC) = %s^2 - %s^2 = %s - %s = %s$\\
$HB - HC = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\
Ta có $HB + HC = %s\\text{ cm}$ và $HB - HC = %s\\text{ cm}$.\\
Do đó:\\
$HB = \\dfrac{%s + %s}{2} = %s\\text{ (cm)}$ và $HC = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                bc,
                bc, ab, ac, ab**2, ac**2, diff_ab_ac,
                diff_ab_ac, bc, diff_bh_hc,
                bc, diff_bh_hc,
                bc, diff_bh_hc, bh, bc, diff_bh_hc, hc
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
    print(bt_dang12_p4_b3_c9_hh8(None))
