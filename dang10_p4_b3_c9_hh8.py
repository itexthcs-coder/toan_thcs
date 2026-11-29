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

def bt_dang10_p4_b3_c9_hh8(self):
    # Dạng 10: Tính độ dài các cạnh trong tam giác vuông có góc 30 độ bằng định lí Pythagore
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
        bc = 2 * k
        ab = k
        ac_sq = bc**2 - ab**2
        ac_str = '%s\\sqrt{3}' % k
        ac_dec = str(Decimal(str(k * math.sqrt(3))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.2);\n'
            '\\coordinate (C) at (3.81,0);\n'
            '\\coordinate (D) at (1.905,1.1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ vuông tại $A$ có $\\widehat{C} = 30^\\circ$ và cạnh huyền $BC = %s\\text{ cm}$. Lấy điểm $D$ trên cạnh $BC$ sao cho $\\widehat{BAD} = 60^\\circ$.\\
a) Chứng minh tam giác $ABD$ là tam giác đều, từ đó tính độ dài cạnh $AB$.\\
b) Áp dụng định lí Pythagore, tính độ dài cạnh góc vuông $AC$ (viết kết quả dưới dạng căn thức và làm tròn đến chữ số thập phân thứ hai).'''
            % (bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Trong tam giác $ABC$ vuông tại $A$, ta có:\\
$\\widehat{B} + \\widehat{C} = 90^\\circ \\Rightarrow \\widehat{B} = 90^\\circ - 30^\\circ = 60^\\circ$.\\
Xét tam giác $ABD$ có $\\widehat{B} = 60^\\circ$ và $\\widehat{BAD} = 60^\\circ$, suy ra:\\
$\\widehat{ADB} = 180^\\circ - (60^\\circ + 60^\\circ) = 60^\\circ$.\\
Vậy tam giác $ABD$ là tam giác đều, do đó $AB = BD = AD$.\\
Mặt khác, $\\widehat{DAC} = \\widehat{BAC} - \\widehat{BAD} = 90^\\circ - 60^\\circ = 30^\\circ = \\widehat{C}$ nên tam giác $ADC$ cân tại $D$, suy ra $AD = DC$.\\
Từ đó $AB = BD = DC = \\dfrac{1}{2}BC = \\dfrac{1}{2} \\cdot %s = %s\\text{ (cm)}$.
\\item Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\
$BC^2 = AB^2 + AC^2 \\Rightarrow AC^2 = BC^2 - AB^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $AC = \\sqrt{%s} = %s \\approx %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                bc, ab,
                bc, ab, bc**2, ab**2, ac_sq,
                ac_sq, ac_str, ac_dec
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
    print(bt_dang10_p4_b3_c9_hh8(None))
