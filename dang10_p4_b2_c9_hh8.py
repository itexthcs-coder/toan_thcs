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
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = f"{val:.6f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return f"\\dfrac{{{val.numerator}}}{{{val.denominator}}}"
    return str(val)

def bt_dang10_p4_b2_c9_hh8(self):
    # Dạng 10: Hệ thức cạnh và chứng minh bất đẳng thức độ dài qua tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ad = randint(2, 5)
        dc = randint(ad + 3, 12)
        ac = ad + dc
        ab_sq = ad * ac

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (5.6,0);
\\coordinate (A) at (1.4,2.8);
\\coordinate (D) at (2.8,1.87);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);
\\draw[line width=1pt, dashed] (A)--(M);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[above right] {$D$};
\\fill (M) circle (1pt) node[below] {$M$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có $AB < AC$. Trên cạnh $AC$ lấy điểm $D$ sao cho $\\widehat{ABD} = \\widehat{ACB}$, biết $AD = %s\\text{ cm}$ và $DC = %s\\text{ cm}$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABD \\sim \\Delta ACB$ và tính độ dài cạnh $AB$.
\\item Gọi $M$ là trung điểm của $BC$. Chứng minh rằng $AB^2 + AC^2 > 2AM^2$.
\\end{enumEX}""" % (ad, dc, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABD$ và $\\Delta ACB$, ta có:\\\\
$\\widehat{A}$ là góc chung;\\\\
$\\widehat{ABD} = \\widehat{ACB}$ (theo giả thiết).\\\\
Vậy $\\Delta ABD \\sim \\Delta ACB$ (g.g), suy ra $\\dfrac{AB}{AC} = \\dfrac{AD}{AB}$, hay $AB^2 = AD \\cdot AC$.\\\\
Ta có $AC = AD + DC = %s + %s = %s\\text{ (cm)}$.\\\\
Thay số: $AB^2 = %s \\cdot %s = %s$, suy ra $AB = \\sqrt{%s}\\text{ cm}$.
\\item Trên tia đối của tia $MA$ lấy điểm $E$ sao cho $ME = MA$. Khi đó tứ giác $ABEC$ là hình bình hành (vì hai đường chéo $AE$ và $BC$ cắt nhau tại trung điểm $M$ của mỗi đường), suy ra $BE = AC$.\\\\
Xét $\\Delta ABE$, theo bất đẳng thức tam giác ta có $AE < AB + BE = AB + AC$, hay $2AM < AB + AC$.\\\\
Bình phương hai vế (do cả hai vế đều dương), ta được $4AM^2 < (AB + AC)^2$.\\\\
Mặt khác, với hai số thực $AB, AC$ phân biệt ($AB < AC$) ta luôn có $(AB - AC)^2 > 0$, khai triển được $AB^2 + AC^2 > 2AB \\cdot AC$.\\\\
Cộng $AB^2 + AC^2$ vào hai vế ta có $2(AB^2 + AC^2) > (AB + AC)^2 > 4AM^2$.\\\\
Chia cả hai vế cho $2$, ta suy ra $AB^2 + AC^2 > 2AM^2$ (điều phải chứng minh).
\\end{enumEX}""" % (ad, dc, ac, ad, ac, ab_sq, ab_sq))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
