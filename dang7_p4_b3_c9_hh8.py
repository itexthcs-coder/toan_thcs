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

def bt_dang7_p4_b3_c9_hh8(self):
    # Dạng 7: Vận dụng định lí Pythagore vào hình thang cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Kẻ AH, BK vuông góc CD => DH = CK = (CD - AB)/2, HK = AB
        # Chọn (DH, AH, AD) là bộ ba Pythagore, và AB sao cho KC = AB + DH và (KC, AH, AC) cũng là bộ ba Pythagore!
        # 1) DH = 6, AH = 8, AD = 10; AB = 9 => CD = 21, KC = 15, AC = sqrt(15^2 + 8^2) = 17
        # 2) DH = 5, AH = 12, AD = 13; AB = 11 => CD = 21, KC = 16, AC = sqrt(16^2 + 12^2) = 20
        # 3) DH = 9, AH = 12, AD = 15; AB = 7 => CD = 25, KC = 16, AC = sqrt(16^2 + 12^2) = 20
        # 4) DH = 8, AH = 15, AD = 17; AB = 12 => CD = 28, KC = 20, AC = sqrt(20^2 + 15^2) = 25
        # 5) DH = 12, AH = 16, AD = 20; AB = 18 => CD = 42, KC = 30, AC = sqrt(30^2 + 16^2) = 34
        configs = [
            (9, 21, 10, 6, 8, 17),
            (11, 21, 13, 5, 12, 20),
            (7, 25, 15, 9, 12, 20),
            (12, 28, 17, 8, 15, 25),
            (18, 42, 20, 12, 16, 34)
        ]
        ab, cd, ad, dh, ah, ac = random.choice(configs)
        hc = ab + dh

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (H) at (1.2,0);\n'
            '\\coordinate (K) at (3.8,0);\n'
            '\\coordinate (A) at (1.2,2.2);\n'
            '\\coordinate (B) at (3.8,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
            '\\draw[line width=1pt, dashed] (A)--(H) (B)--(K);\n'
            '\\draw[line width=1pt] (1.2,0.25)--(1.45,0.25)--(1.45,0);\n'
            '\\draw[line width=1pt] (3.8,0.25)--(3.55,0.25)--(3.55,0);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình thang cân $ABCD$ ($AB // CD$, $AB < CD$) có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $CD = %s\\text{ cm}$ và cạnh bên $AD = %s\\text{ cm}$.\\
a) Kẻ hai đường cao $AH$ và $BK$ ($H, K \\in CD$). Tính độ dài $DH$ và chiều cao $AH$ của hình thang cân.\\
b) Tính độ dài đường chéo $AC$ của hình thang cân đó.'''
            % (ab, cd, ad)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $ABCD$ là hình thang cân có $AB // CD$ nên $AD = BC = %s\\text{ cm}$ và $\\widehat{D} = \\widehat{C}$.\\
Xét hai tam giác vuông $\\triangle AHD$ ($\\widehat{AHD} = 90^\\circ$) và $\\triangle BKC$ ($\\widehat{BKC} = 90^\\circ$), ta có:\\
- $AD = BC$;\\
- $\\widehat{D} = \\widehat{C}$.\\
Do đó $\\triangle AHD = \\triangle BKC$ (cạnh huyền - góc nhọn), suy ra $DH = CK$.\\
Mặt khác, tứ giác $ABKH$ là hình chữ nhật nên $HK = AB = %s\\text{ cm}$.\\
Vì $CD = DH + HK + CK = 2DH + AB$ nên:\\
$DH = \\dfrac{CD - AB}{2} = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $AHD$ vuông tại $H$, ta có:\\
$AD^2 = AH^2 + DH^2 \\Rightarrow AH^2 = AD^2 - DH^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $AH = %s\\text{ cm}$.
\\item Ta có $HC = HK + CK = %s + %s = %s\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $AHC$ vuông tại $H$, ta có:\\
$AC^2 = AH^2 + HC^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $AC = %s\\text{ cm}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ad, ab, cd, ab, dh,
                ad, dh, ad**2, dh**2, ah**2,
                ah,
                ab, dh, hc,
                ah, hc, ah**2, hc**2, ac**2,
                ac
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
    print(bt_dang7_p4_b3_c9_hh8(None))
