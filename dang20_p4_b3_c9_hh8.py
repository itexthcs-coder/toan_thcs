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

def bt_dang20_p4_b3_c9_hh8(self):
    # Dạng 20: Ứng dụng thực tế - Tính chiều dài hàng rào đường chéo và diện tích mảnh đất tứ giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Tứ giác ABCD có góc A = góc C = 90 độ.
        # Đường chéo BD là cạnh huyền chung của 2 tam giác vuông ABD và CBD:
        # BD^2 = AB^2 + AD^2 = BC^2 + CD^2
        configs = [
            (24, 7, 15, 20, 25),
            (20, 15, 24, 7, 25),
            (12, 5, 13, 0, 13), # bỏ
            (15, 8, 17, 0, 17), # bỏ
            (63, 16, 33, 56, 65),
            (33, 56, 63, 16, 65),
            (36, 15, 39, 0, 39), # bỏ
            (40, 9, 41, 0, 41), # bỏ
            (48, 14, 30, 40, 50),
            (30, 40, 48, 14, 50)
        ]
        valid_configs = [
            (24, 7, 15, 20, 25),
            (20, 15, 24, 7, 25),
            (63, 16, 33, 56, 65),
            (33, 56, 63, 16, 65),
            (48, 14, 30, 40, 50),
            (30, 40, 48, 14, 50)
        ]
        ab, ad, bc, cd, bd = random.choice(valid_configs)
        s_abd = (ab * ad) // 2
        s_bcd = (bc * cd) // 2
        s_total = s_abd + s_bcd

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (D) at (4.5,0);\n'
            '\\coordinate (A) at (1.0,1.9);\n'
            '\\coordinate (C) at (3.2,-2.1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (B)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một mảnh đất hình tứ giác $ABCD$ có các kích thước đo được như sau: góc tại đỉnh $A$ và đỉnh $C$ đều là góc vuông ($\\widehat{A} = \\widehat{C} = 90^\\circ$), cạnh $AB = %s\\text{ m}$, cạnh $AD = %s\\text{ m}$ và cạnh $BC = %s\\text{ m}$. Chủ mảnh đất muốn làm một hàng rào ngăn cách theo đường chéo $BD$ và tính tổng diện tích toàn bộ mảnh đất.\\
a) Tính chiều dài hàng rào $BD$ và độ dài cạnh $CD$ của mảnh đất.\\
b) Tính tổng diện tích của mảnh đất $ABCD$.'''
            % (ab, ad, bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $\\widehat{A} = 90^\\circ$ nên tam giác $ABD$ vuông tại $A$.\\
Áp dụng định lí Pythagore cho tam giác $ABD$ vuông tại $A$, ta có:\\
$BD^2 = AB^2 + AD^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $BD = %s\\text{ m}$.\\
Vì $\\widehat{C} = 90^\\circ$ nên tam giác $BCD$ vuông tại $C$.\\
Áp dụng định lí Pythagore cho tam giác $BCD$ vuông tại $C$, ta có:\\
$BD^2 = BC^2 + CD^2 \\Rightarrow CD^2 = BD^2 - BC^2 = %s - %s^2 = %s - %s = %s$.\\
Suy ra $CD = %s\\text{ m}$.\\
Vậy chiều dài hàng rào $BD$ là $%s\\text{ m}$ và cạnh $CD$ dài $%s\\text{ m}$.
\\item Diện tích mảnh đất $ABCD$ bằng tổng diện tích hai tam giác vuông $ABD$ và $BCD$:\\
- Diện tích tam giác $ABD$ vuông tại $A$ là:\\
$S_{ABD} = \\dfrac{1}{2}AB \\cdot AD = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\
- Diện tích tam giác $BCD$ vuông tại $C$ là:\\
$S_{BCD} = \\dfrac{1}{2}BC \\cdot CD = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\
Tổng diện tích của mảnh đất $ABCD$ là:\\
$S_{ABCD} = S_{ABD} + S_{BCD} = %s + %s = %s\\text{ (m}^2\\text{)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, ad, ab**2, ad**2, bd**2,
                bd,
                bd**2, bc, bd**2, bc**2, cd**2,
                cd,
                bd, cd,
                ab, ad, s_abd,
                bc, cd, s_bcd,
                s_abd, s_bcd, s_total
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
    print(bt_dang20_p4_b3_c9_hh8(None))
