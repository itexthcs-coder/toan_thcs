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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang3_p4_b2_c10_hh7(self):
    # Hình thang vuông MNPQ vuông tại M, N: MN là chiều cao thang, MQ đáy lớn, NP đáy nhỏ, PQ cạnh xiên
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    dx, dy, c_xien = random.choice(triples)
    b = random.randint(4, 10)  # NP
    a = b + dx                 # MQ
    h_thang = dy               # MN
    H = random.randint(8, 16)  # MM'
    chu_vi = a + b + h_thang + c_xien
    sxq = chu_vi * H
    s_day = Fraction((a + b) * h_thang, 2)
    stp = sxq + 2 * s_day
    v = s_day * H

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (M) at (0,0.9);\n"
        "\\coordinate (N) at (0.9,0);\n"
        "\\coordinate (P) at (2.7,0);\n"
        "\\coordinate (Q) at (3.2,0.9);\n"
        "\\coordinate (M1) at (0,3.5);\n"
        "\\coordinate (N1) at (0.9,2.6);\n"
        "\\coordinate (P1) at (2.7,2.6);\n"
        "\\coordinate (Q1) at (3.2,3.5);\n"
        "\\draw[line width=1pt] (M)--(N)--(P)--(Q)--(Q1)--(P1)--(N1)--(M1)--cycle (M1)--(Q1) (N)--(N1) (P)--(P1);\n"
        "\\draw[line width=1pt, dashed] (M)--(Q);\n"
        "\\fill (M) circle (1pt) node[left] {$M$};\n"
        "\\fill (N) circle (1pt) node[below left] {$N$};\n"
        "\\fill (P) circle (1pt) node[below right] {$P$};\n"
        "\\fill (Q) circle (1pt) node[right] {$Q$};\n"
        "\\fill (M1) circle (1pt) node[above left] {$M'$};\n"
        "\\fill (N1) circle (1pt) node[below left] {$N'$};\n"
        "\\fill (P1) circle (1pt) node[below right] {$P'$};\n"
        "\\fill (Q1) circle (1pt) node[above right] {$Q'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        """Cho hình lăng trụ đứng tứ giác $MNPQ.M'N'P'Q'$ có đáy $MNPQ$ là hình thang vuông tại $M$ và $N$ (như hình vẽ), với $MQ = %s\\text{ cm}$, $NP = %s\\text{ cm}$, $MN = %s\\text{ cm}$, $PQ = %s\\text{ cm}$ và chiều cao $MM' = %s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Kể tên hai mặt đáy, bốn mặt bên và bốn cạnh bên của hình lăng trụ đứng tứ giác trên.
\\item Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình lăng trụ đứng $MNPQ.M'N'P'Q'$.
\\end{enumEX}"""
        % (str(a), str(b), str(h_thang), str(c_xien), str(H), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Hình lăng trụ đứng tứ giác $MNPQ.M'N'P'Q'$ có:
\\begin{itemize}
\\item Hai mặt đáy: hình thang $MNPQ$ và hình thang $M'N'P'Q'$.
\\item Bốn mặt bên là các hình chữ nhật: $MNN'M'$, $NPP'N'$, $PQQ'P'$, $QMM'Q'$.
\\item Bốn cạnh bên song song và bằng nhau: $MM', NN', PP', QQ'$.
\\end{itemize}
\\item Chu vi mặt đáy hình thang $MNPQ$ là:\\\\
$C = MQ + NP + MN + PQ = %s + %s + %s + %s = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình lăng trụ đứng là:\\\\
$S_{\\text{xq}} = C \\cdot MM' = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích mặt đáy hình thang vuông $MNPQ$ là:\\\\
$S_{\\text{đáy}} = \\dfrac{(MQ + NP) \\cdot MN}{2} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình lăng trụ đứng là:\\\\
$S_{\\text{tp}} = S_{\\text{xq}} + 2 S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình lăng trụ đứng là:\\\\
$V = S_{\\text{đáy}} \\cdot MM' = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(a), str(b), str(h_thang), str(c_xien), str(chu_vi),
           str(chu_vi), str(H), str(sxq),
           str(a), str(b), str(h_thang), fmt_num(s_day),
           str(sxq), fmt_num(s_day), fmt_num(stp),
           fmt_num(s_day), str(H), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
