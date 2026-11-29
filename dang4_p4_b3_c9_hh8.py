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

def bt_dang4_p4_b3_c9_hh8(self):
    # Dạng 4: Tứ giác có hai đường chéo vuông góc - Chứng minh đẳng thức và tính cạnh thứ tư
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn các số sao cho AB^2 + CD^2 = AD^2 + BC^2 và tất cả đều nguyên
        configs = [
            (7, 9, 3, 11),
            (6, 13, 9, 11),
            (8, 11, 4, 13),
            (10, 15, 6, 17),
            (12, 16, 8, 18)
        ]
        # Ta dùng các bộ số thỏa mãn a^2 + c^2 = b^2 + d^2:
        # Ví dụ: 5^2 + 10^2 = 25 + 100 = 125 = 2^2 + 11^2
        # 7^2 + 9^2 = 49 + 81 = 130 = 3^2 + 11^2
        # 6^2 + 17^2 = 36 + 289 = 325 = 10^2 + 15^2
        # 8^2 + 19^2 = 64 + 361 = 425 = 13^2 + 16^2
        # 9^2 + 17^2 = 81 + 289 = 370 = 3^2 + 19^2
        valid_quads = [
            (7, 9, 3, 11),
            (5, 10, 2, 11),
            (6, 17, 10, 15),
            (8, 19, 13, 16),
            (9, 17, 3, 19)
        ]
        ab, cd, ad, bc = random.choice(valid_quads)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (-1.8,0);\n'
            '\\coordinate (C) at (2.6,0);\n'
            '\\coordinate (B) at (0,2.2);\n'
            '\\coordinate (D) at (0,-1.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tứ giác $ABCD$ có hai đường chéo $AC$ và $BD$ vuông góc với nhau tại $O$.\\
a) Chứng minh rằng tổng bình phương hai cạnh đối diện này bằng tổng bình phương hai cạnh đối diện kia, tức là $AB^2 + CD^2 = AD^2 + BC^2$.\\
b) Biết $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $AD = %s\\text{ cm}$. Hãy tính độ dài cạnh $BC$.'''
            % (ab, cd, ad)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $AC \\perp BD$ tại $O$ nên các tam giác $OAB$, $OBC$, $OCD$, $ODA$ đều là các tam giác vuông tại $O$.\\
Áp dụng định lí Pythagore cho từng tam giác vuông trên, ta có:\\
- Trong $\\triangle OAB$ vuông tại $O$: $AB^2 = OA^2 + OB^2$. (1)\\
- Trong $\\triangle OCD$ vuông tại $O$: $CD^2 = OC^2 + OD^2$. (2)\\
- Trong $\\triangle OAD$ vuông tại $O$: $AD^2 = OA^2 + OD^2$. (3)\\
- Trong $\\triangle OBC$ vuông tại $O$: $BC^2 = OB^2 + OC^2$. (4)\\
Cộng vế theo vế của (1) và (2), ta được:\\
$AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2$.\\
Cộng vế theo vế của (3) và (4), ta được:\\
$AD^2 + BC^2 = OA^2 + OD^2 + OB^2 + OC^2$.\\
Vậy $AB^2 + CD^2 = AD^2 + BC^2$ (điều phải chứng minh).
\\item Thay $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $AD = %s\\text{ cm}$ vào hệ thức ở câu a, ta có:\\
$%s^2 + %s^2 = %s^2 + BC^2$\\
$%s + %s = %s + BC^2$\\
$%s = %s + BC^2$\\
$BC^2 = %s - %s = %s$.\\
Suy ra $BC = %s\\text{ cm}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, cd, ad,
                ab, cd, ad,
                ab**2, cd**2, ad**2,
                ab**2 + cd**2, ad**2,
                ab**2 + cd**2, ad**2, bc**2,
                bc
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
    print(bt_dang4_p4_b3_c9_hh8(None))
