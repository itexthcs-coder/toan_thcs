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

def bt_dang6_p4_b3_c9_hh8(self):
    # Dạng 6: Vận dụng định lí Pythagore vào hình thang vuông tính đường cao và đường chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn các thông số để AD và AC nguyên hoặc căn đẹp:
        # Kẻ BH vuông góc CD tại H => ABHD là hình chữ nhật => DH = AB, BH = AD, HC = CD - AB
        # Chọn (HC, BH, BC) là bộ ba Pythagore, và AB sao cho AB^2 + AD^2 = AC^2 cũng nguyên!
        # Bộ đẹp:
        # 1) HC = 3, BH = AD = 4, BC = 5; AB = 3 => CD = 6, AC = sqrt(3^2 + 4^2) = 5
        # 2) HC = 6, BH = AD = 8, BC = 10; AB = 6 => CD = 12, AC = 10
        # 3) HC = 5, BH = AD = 12, BC = 13; AB = 9 => CD = 14, AC = sqrt(9^2 + 12^2) = 15
        # 4) HC = 9, BH = AD = 12, BC = 15; AB = 16 => CD = 25, AC = sqrt(16^2 + 12^2) = 20
        # 5) HC = 8, BH = AD = 15, BC = 17; AB = 20 => CD = 28, AC = sqrt(20^2 + 15^2) = 25
        configs = [
            (3, 6, 5, 4, 5),
            (6, 12, 10, 8, 10),
            (9, 14, 13, 12, 15),
            (16, 25, 15, 12, 20),
            (20, 28, 17, 15, 25)
        ]
        ab, cd, bc, ad, ac = random.choice(configs)
        hc = cd - ab

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (B) at (2.7,2.5);\n'
            '\\coordinate (H) at (2.7,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
            '\\draw[line width=1pt, dashed] (B)--(H);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] (0,2.25)--(0.25,2.25)--(0.25,2.5);\n'
            '\\draw[line width=1pt] (2.7,0.25)--(2.95,0.25)--(2.95,0);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^\\circ$) có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $CD = %s\\text{ cm}$ và cạnh bên $BC = %s\\text{ cm}$.\\
a) Tính độ dài đường cao $AD$ của hình thang.\\
b) Tính độ dài đường chéo $AC$ và diện tích hình thang $ABCD$.'''
            % (ab, cd, bc)
        )

        dien_tich = (ab + cd) * ad // 2

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Kẻ $BH \\perp CD$ tại $H$ ($H \\in CD$).\\
Tứ giác $ABHD$ có $\\widehat{A} = \\widehat{D} = \\widehat{BHD} = 90^\\circ$ nên $ABHD$ là hình chữ nhật.\\
Suy ra $DH = AB = %s\\text{ cm}$ và $BH = AD$.\\
Vì $H$ nằm trên đoạn thẳng $CD$ nên:\\
$HC = CD - DH = %s - %s = %s\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $BHC$ vuông tại $H$, ta có:\\
$BC^2 = BH^2 + HC^2 \\Rightarrow BH^2 = BC^2 - HC^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $BH = %s\\text{ cm}$, do đó $AD = %s\\text{ cm}$.
\\item Áp dụng định lí Pythagore cho tam giác $ADC$ vuông tại $D$, ta có:\\
$AC^2 = AD^2 + CD^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $AC = %s\\text{ cm}$.\\
Diện tích hình thang vuông $ABCD$ là:\\
$S_{ABCD} = \\dfrac{(AB + CD) \\cdot AD}{2} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, cd, ab, hc,
                bc, hc, bc**2, hc**2, ad**2,
                ad, ad,
                ad, cd, ad**2, cd**2, ac**2,
                ac,
                ab, cd, ad, dien_tich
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
    print(bt_dang6_p4_b3_c9_hh8(None))
