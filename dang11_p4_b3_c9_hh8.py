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

def bt_dang11_p4_b3_c9_hh8(self):
    # Dạng 11: Chứng minh tam giác vuông thông qua biểu thức đại số của ba cạnh (Định lí Pythagore đảo)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.randint(3, 8)
        n = random.randint(1, m - 1)
        a_val = m**2 - n**2
        b_val = 2 * m * n
        c_val = m**2 + n**2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.4);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\node[left] at (0,1.2) {$m^2 - n^2$};\n'
            '\\node[below] at (1.8,0) {$2mn$};\n'
            '\\node[above right] at (1.8,1.2) {$m^2 + n^2$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có độ dài ba cạnh lần lượt là $AB = m^2 - n^2$, $AC = 2mn$ và $BC = m^2 + n^2$ (với $m, n$ là các số dương và $m > n$).\\
a) Bằng cách khai triển các hằng đẳng thức, hãy chứng minh rằng tam giác $ABC$ luôn là tam giác vuông với mọi giá trị thỏa mãn điều kiện của $m, n$.\\
b) Tính độ dài ba cạnh và diện tích của tam giác $ABC$ khi $m = %s$ và $n = %s$ (đơn vị độ dài: $\\text{cm}$).'''
            % (m, n)
        )

        dien_tich = (a_val * b_val) // 2

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Ta tính bình phương độ dài ba cạnh của tam giác $ABC$:\\
- $AB^2 = (m^2 - n^2)^2 = m^4 - 2m^2n^2 + n^4$.\\
- $AC^2 = (2mn)^2 = 4m^2n^2$.\\
- $BC^2 = (m^2 + n^2)^2 = m^4 + 2m^2n^2 + n^4$.\\
Cộng $AB^2$ và $AC^2$, ta được:\\
$AB^2 + AC^2 = m^4 - 2m^2n^2 + n^4 + 4m^2n^2 = m^4 + 2m^2n^2 + n^4 = BC^2$.\\
Theo định lí Pythagore đảo, tam giác $ABC$ luôn vuông tại $A$ với mọi $m > n > 0$.
\\item Với $m = %s$ và $n = %s$, độ dài ba cạnh của tam giác $ABC$ là:\\
- $AB = %s^2 - %s^2 = %s - %s = %s\\text{ (cm)}$.\\
- $AC = 2 \\cdot %s \\cdot %s = %s\\text{ (cm)}$.\\
- $BC = %s^2 + %s^2 = %s + %s = %s\\text{ (cm)}$.\\
Vì tam giác $ABC$ vuông tại $A$ nên diện tích của tam giác $ABC$ là:\\
$S_{ABC} = \\dfrac{1}{2}AB \\cdot AC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                m, n,
                m, n, m**2, n**2, a_val,
                m, n, b_val,
                m, n, m**2, n**2, c_val,
                a_val, b_val, dien_tich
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
    print(bt_dang11_p4_b3_c9_hh8(None))
