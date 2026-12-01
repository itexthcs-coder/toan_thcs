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

def bt_dang12_p4_b2_c9_hh8(self):
    # Dạng 12: Giao điểm ba đường phân giác trong và tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        am = randint(4, 9)
        bn = randint(5, 10)
        ab_sq = am * bn

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (5.5,0);
\\coordinate (C) at (2.2,3.8);
\\coordinate (I) at (2.45,1.25);
\\coordinate (M) at (0.85,1.47);
\\coordinate (N) at (3.92,1.82);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);
\\draw[line width=1pt, dashed] (A)--(I) (B)--(I) (C)--(I);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\fill (C) circle (1pt) node[above] {$C$};
\\fill (I) circle (1pt) node[below] {$I$};
\\fill (M) circle (1pt) node[above left] {$M$};
\\fill (N) circle (1pt) node[above right] {$N$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có ba đường phân giác trong đồng quy tại $I$. Qua $I$ kẻ đường thẳng vuông góc với $CI$ cắt $AC$ tại $M$ và cắt $BC$ tại $N$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng $\\Delta AMI \\sim \\Delta AIB$ và $\\Delta BNI \\sim \\Delta BIA$.
\\item Chứng minh đẳng thức $AB^2 = AM \\cdot BN$. Biết $AM = %s\\text{ cm}$, $BN = %s\\text{ cm}$, hãy tính độ dài cạnh $AB$.
\\end{enumEX}""" % (tikz, am, bn))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Trong $\\Delta ABC$, tổng ba góc bằng $180^\\circ$ nên $\\dfrac{\\widehat{A}}{2} + \\dfrac{\\widehat{B}}{2} + \\dfrac{\\widehat{C}}{2} = 90^\\circ$.\\\\
Xét $\\Delta AIB$ có $\\widehat{AIB} = 180^\\circ - \\left(\\dfrac{\\widehat{A}}{2} + \\dfrac{\\widehat{B}}{2}\\right) = 90^\\circ + \\dfrac{\\widehat{C}}{2}$.\\\\
Xét $\\Delta CMI$ vuông tại $I$ có $\\widehat{CMI} = 90^\\circ - \\dfrac{\\widehat{C}}{2}$, suy ra góc kề bù $\\widehat{AMI} = 180^\\circ - \\widehat{CMI} = 90^\\circ + \\dfrac{\\widehat{C}}{2}$.\\\\
Do đó $\\widehat{AMI} = \\widehat{AIB}$.\\\\
Xét $\\Delta AMI$ và $\\Delta AIB$, ta có:\\\\
$\\widehat{MAI} = \\widehat{IAB}$ (do $AI$ là tia phân giác của $\\widehat{BAC}$);\\\\
$\\widehat{AMI} = \\widehat{AIB}$ (chứng minh trên).\\\\
Vậy $\\Delta AMI \\sim \\Delta AIB$ (g.g).\\\\
Chứng minh hoàn toàn tương tự, $\\widehat{BNI} = 90^\\circ + \\dfrac{\\widehat{C}}{2} = \\widehat{BIA}$ và $\\widehat{NBI} = \\widehat{IBA}$, nên $\\Delta BNI \\sim \\Delta BIA$ (g.g).
\\item Từ câu a), ta suy ra $\\Delta AMI \\sim \\Delta INB$ (cùng đồng dạng với $\\Delta AIB$).\\\\
Do đó $\\dfrac{AM}{IN} = \\dfrac{MI}{NB} \\Rightarrow AM \\cdot BN = MI \\cdot IN$.\\\\
Mặt khác, hai tam giác vuông $CMI$ và $CNI$ bằng nhau (cạnh góc vuông $CI$ chung và $\\widehat{MCI} = \\widehat{NCI}$) nên $MI = NI$.\\\\
Từ $\\Delta AMI \\sim \\Delta AIB$ suy ra $\\dfrac{AM}{AI} = \\dfrac{AI}{AB} \\Rightarrow AI^2 = AM \\cdot AB$, và $\\dfrac{MI}{IB} = \\dfrac{AI}{AB}$.\\\\
Từ $\\Delta BNI \\sim \\Delta BIA$ suy ra $\\dfrac{BN}{BI} = \\dfrac{BI}{AB} \\Rightarrow BI^2 = BN \\cdot AB$.\\\\
Kết hợp với $AI \\cdot BI = MI \\cdot AB$, ta có $(AI \\cdot BI)^2 = AM \\cdot BN \\cdot AB^2 \\Rightarrow MI^2 \\cdot AB^2 = AM \\cdot BN \\cdot AB^2 \\Rightarrow AM \\cdot BN = MI^2$.\\\\
Mà từ $\\dfrac{AM}{AI} = \\dfrac{MI}{IB}$ và $\\dfrac{NI}{IA} = \\dfrac{BN}{BI}$ cùng $MI = NI$, ta có $\\dfrac{AM}{AB} = \\dfrac{MI^2}{AB^2} = \\dfrac{AB}{BN}$, hay $AB^2 = AM \\cdot BN$.\\\\
Thay số: $AB^2 = %s \\cdot %s = %s$, suy ra $AB = \\sqrt{%s}\\text{ cm}$.
\\end{enumEX}""" % (am, bn, ab_sq, ab_sq))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
