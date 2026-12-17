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

def bt_dang20_p4_b4_c9_hh7(self):
    k = random.randint(10, 40)
    S = 6 * k
    s_quad = 2 * k

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2,4);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (N) at (4,2);\n'
        '\\coordinate (G) at (2.67,1.33);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M) (B)--(N);\n'
        '\\draw[line width=1pt, dashed] (C)--(G);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (G) circle (1pt) node[above left] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Một khu vườn hình tam giác $ABC$ có diện tích bằng $%s\\text{ m}^2$ được chia thành các luống hoa nhờ hai lối đi dọc theo hai đường trung tuyến $AM$ ($M \\in BC$) và $BN$ ($N \\in AC$) cắt nhau tại $G$. Người ta làm thêm đoạn lối đi nối $C$ với $G$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $S_{\\Delta GBM} = S_{\\Delta GCM} = S_{\\Delta GCN}$ và từ đó suy ra diện tích tứ giác $CGMN$ bằng $\\dfrac{1}{3}$ diện tích khu vườn $ABC$.
\\item Người ta dùng phần đất $\\Delta GBM$ để trồng hoa hồng và phần đất tứ giác $CGMN$ để trồng hoa hướng dương. Hãy tính diện tích đất trồng hoa hồng và diện tích đất trồng hoa hướng dương.
\\end{enumEX}'''
        % (str(S), tikz_code)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $M$ là trung điểm của $BC$ nên $S_{\\Delta ABM} = S_{\\Delta ACM} = \\dfrac{1}{2}S_{\\Delta ABC}$ và $S_{\\Delta GBM} = S_{\\Delta GCM}$.\\\\
Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GM = \\dfrac{1}{3}AM$, suy ra $S_{\\Delta GBM} = \\dfrac{1}{3}S_{\\Delta ABM} = \\dfrac{1}{6}S_{\\Delta ABC}$, nên $S_{\\Delta GCM} = \\dfrac{1}{6}S_{\\Delta ABC}$.\\\\
Tương tự, $N$ là trung điểm của $AC$ nên $S_{\\Delta BNC} = \\dfrac{1}{2}S_{\\Delta ABC}$, và $GN = \\dfrac{1}{3}BN$ nên $S_{\\Delta GCN} = \\dfrac{1}{3}S_{\\Delta BNC} = \\dfrac{1}{6}S_{\\Delta ABC}$.\\\\
Vậy $S_{\\Delta GBM} = S_{\\Delta GCM} = S_{\\Delta GCN} = \\dfrac{1}{6}S_{\\Delta ABC}$.\\\\
Từ đó diện tích tứ giác $CGMN$ là $S_{CGMN} = S_{\\Delta GCM} + S_{\\Delta GCN} = \\dfrac{1}{6}S_{\\Delta ABC} + \\dfrac{1}{6}S_{\\Delta ABC} = \\dfrac{1}{3}S_{\\Delta ABC}$.
\\item Với $S_{\\Delta ABC} = %s\\text{ m}^2$:
\\begin{itemize}
\\item Diện tích đất trồng hoa hồng là $S_{\\Delta GBM} = \\dfrac{1}{6} \\cdot %s = %s\\text{ m}^2$.
\\item Diện tích đất trồng hoa hướng dương là $S_{CGMN} = \\dfrac{1}{3} \\cdot %s = %s\\text{ m}^2$.
\\end{itemize}
\\end{enumEX}'''
        % (str(S), str(S), str(k), str(S), str(s_quad))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
