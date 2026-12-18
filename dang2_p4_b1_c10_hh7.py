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

def bt_dang2_p4_b1_c10_hh7(self):
    a = random.randint(3, 9)
    sxq = 4 * a * a
    stp = 6 * a * a
    V = a ** 3

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (G) at (2.8,0);\n'
        '\\coordinate (F) at (3.8,1.0);\n'
        '\\coordinate (E) at (1.0,1.0);\n'
        '\\coordinate (Q) at (0,2.8);\n'
        '\\coordinate (P) at (2.8,2.8);\n'
        '\\coordinate (N) at (3.8,3.8);\n'
        '\\coordinate (M) at (1.0,3.8);\n'
        '\\draw[line width=1pt] (H)--(G)--(F)--(N)--(M)--(Q)--cycle (Q)--(P)--(N) (G)--(P);\n'
        '\\draw[line width=1pt, dashed] (E)--(H) (E)--(F) (E)--(M);\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (F) circle (1pt) node[right] {$F$};\n'
        '\\fill (G) circle (1pt) node[below right] {$G$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho hình lập phương $MNPQ.EFGH$ có độ dài cạnh bằng $%s\\text{ cm}$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy kể tên $6$ mặt, $8$ đỉnh, $12$ cạnh và $4$ đường chéo của hình lập phương $MNPQ.EFGH$.
\\item Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình lập phương đó.
\\end{enumEX}'''
        % (str(a), tikz_code)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Các yếu tố của hình lập phương $MNPQ.EFGH$ là:
\\begin{itemize}
\\item $6$ mặt: $MNPQ, EFGH, MNFE, NPGF, PQHG, QMHE$.
\\item $8$ đỉnh: $M, N, P, Q, E, F, G, H$.
\\item $12$ cạnh: $MN, NP, PQ, QM, EF, FG, GH, HE, ME, NF, PG, QH$.
\\item $4$ đường chéo: $MG, NF, PH, QE$.
\\end{itemize}
\\item Diện tích xung quanh là $S_{\\text{xq}} = 4 \\cdot %s^2 = 4 \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích toàn phần là $S_{\\text{tp}} = 6 \\cdot %s^2 = 6 \\cdot %s = %s\\text{ cm}^2$.\\\\
Thể tích của hình lập phương là $V = %s^3 = %s\\text{ cm}^3$.
\\end{enumEX}'''
        % (str(a), str(a * a), str(sxq), str(a), str(a * a), str(stp), str(a), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
