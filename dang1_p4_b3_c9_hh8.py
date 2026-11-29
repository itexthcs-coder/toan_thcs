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

def bt_dang1_p4_b3_c9_hh8(self):
    # Dạng 1: Vận dụng định lí Pythagore tính cạnh đáy tam giác nhọn qua đường cao và xét tính vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        triples = [(5, 12, 13), (9, 12, 15), (8, 15, 17), (7, 24, 25), (10, 24, 26), (12, 16, 20), (15, 20, 25), (12, 35, 37)]
        # Chọn 2 bộ ba có chung đường cao h
        pairs = [
            (12, 5, 13, 9, 15),
            (12, 9, 15, 16, 20),
            (12, 5, 13, 16, 20),
            (15, 8, 17, 20, 25),
            (24, 7, 25, 10, 26),
            (24, 7, 25, 18, 30),
            (20, 15, 25, 21, 29),
            (12, 5, 13, 35, 37)
        ]
        h, bh, ab, ch, ac = random.choice(pairs)
        bc = bh + ch
        ab2_ac2 = ab**2 + ac**2
        bc2 = bc**2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (B) at (-1.5,0);\n'
            '\\coordinate (C) at (2.5,0);\n'
            '\\coordinate (A) at (0,2.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và đường cao $AH = %s\\text{ cm}$ ($H$ nằm giữa $B$ và $C$).\\
a) Tính độ dài cạnh $BC$.\\
b) Chứng minh rằng tam giác $ABC$ không phải là tam giác vuông.'''
            % (ab, ac, h)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $AH$ là đường cao của tam giác $ABC$ nên $AH \\perp BC$ tại $H$, suy ra $\\widehat{AHB} = \\widehat{AHC} = 90^\\circ$.\\
Áp dụng định lí Pythagore cho tam giác $AHB$ vuông tại $H$, ta có:\\
$AB^2 = AH^2 + HB^2 \\Rightarrow HB^2 = AB^2 - AH^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Do đó $HB = %s\\text{ cm}$.\\
Áp dụng định lí Pythagore cho tam giác $AHC$ vuông tại $H$, ta có:\\
$AC^2 = AH^2 + HC^2 \\Rightarrow HC^2 = AC^2 - AH^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Do đó $HC = %s\\text{ cm}$.\\
Vì điểm $H$ nằm giữa hai điểm $B$ và $C$ nên:\\
$BC = HB + HC = %s + %s = %s\\text{ (cm)}$.
\\item Ta có bảng tổng hợp bình phương độ dài ba cạnh của tam giác $ABC$:\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$AB^2$ & $AC^2$ & $BC^2$ \\\\
\\hline
$%s^2 = %s$ & $%s^2 = %s$ & $%s^2 = %s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Nhận thấy $BC$ là cạnh có độ dài lớn nhất trong tam giác $ABC$ và:\\
$AB^2 + AC^2 = %s + %s = %s \\neq %s = BC^2$.\\
Theo định lí Pythagore đảo, tam giác $ABC$ không phải là tam giác vuông.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, h, ab**2, h**2, bh**2, bh,
                ac, h, ac**2, h**2, ch**2, ch,
                bh, ch, bc,
                ab, ab**2, ac, ac**2, bc, bc2,
                ab**2, ac**2, ab2_ac2, bc2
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
    print(bt_dang1_p4_b3_c9_hh8(None))
