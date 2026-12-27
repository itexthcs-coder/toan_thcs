# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang1_p4_b2_c5_hh6(self):
    # Dạng 1: Chứng minh và tính toán tính chất hình bình hành qua phép quay nửa vòng quanh tâm O (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    ab = random.choice([8, 9, 10, 12, 14])
    bc = random.choice([5, 6, 7])
    oa = random.choice([6, 7, 8])
    ob = random.choice([4, 5])
    alpha = random.choice([65, 70, 75, 80, 105, 110])

    ac = 2 * oa
    bd = 2 * ob
    sum_diag = ac + bd
    cv_oab = oa + ob + ab
    cv_obc = ob + oa + bc
    diff_cv = ab - bc

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,0);\n'
        '\\coordinate (%s) at (3.8,0);\n'
        '\\coordinate (%s) at (5.0,2.2);\n'
        '\\coordinate (%s) at (1.2,2.2);\n'
        '\\coordinate (O) at (2.5,1.1);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (%s)--(%s) (%s)--(%s);\n'
        '\\fill (O) circle (1pt) node[above=2pt] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d3, d2, d1, d0, d0, d1, d2, d3, d0, d2, d1, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình bình hành $%s$ có tâm đối xứng $O$ là giao điểm của hai đường chéo $%s%s$ và $%s%s$ (như hình vẽ). Biết $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$, $O%s = %s\\text{ cm}$, $O%s = %s\\text{ cm}$ và góc $\\widehat{%s%s%s} = %s^\\circ$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bằng tính chất quay nửa vòng quanh tâm đối xứng $O$, hãy giải thích vì sao $O$ là trung điểm của mỗi đường chéo, các cặp cạnh đối bằng nhau và tìm số đo góc $\\widehat{%s%s%s}$.\n'
        '\\item Tính tổng độ dài hai đường chéo $%s%s + %s%s$ và tính hiệu chu vi giữa tam giác $O%s%s$ và tam giác $O%s%s$.\n'
        '\\end{enumEX}'
        % (ten, d0, d2, d1, d3, d0, d1, ab, d1, d2, bc, d0, oa, d1, ob, d0, d1, d2, alpha, tikz, d2, d3, d0, d0, d2, d1, d3, d0, d1, d1, d2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình bình hành $%s$ một nửa vòng ($180^\\circ$) quanh tâm đối xứng $O$, hình thu được chồng khít lên chính nó: đỉnh $%s$ đổi chỗ với $%s$, đỉnh $%s$ đổi chỗ với $%s$.\\\\\n'
        'Do đó đoạn thẳng $O%s$ chồng khít lên $O%s$ và $O%s$ chồng khít lên $O%s$, tức $O%s = O%s$ và $O%s = O%s$, suy ra $O$ là trung điểm của cả hai đường chéo $%s%s$ và $%s%s$.\\\\\n'
        'Tương tự, cạnh $%s%s$ chồng khít lên $%s%s$ nên $%s%s = %s%s$; cạnh $%s%s$ chồng khít lên $%s%s$ nên $%s%s = %s%s$; góc $\\widehat{%s%s%s}$ chồng khít lên góc $\\widehat{%s%s%s}$ nên $\\widehat{%s%s%s} = %s^\\circ$.\n'
        '\\item Ta có $%s%s = 2 \\cdot O%s = 2 \\cdot %s = %s\\text{ (cm)}$ và $%s%s = 2 \\cdot O%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài hai đường chéo là: $%s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi tam giác $O%s%s$ là: $%s + %s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi tam giác $O%s%s$ là: $%s + %s + %s = %s\\text{ (cm)}$ (do $O%s = O%s = %s\\text{ cm}$).\\\\\n'
        'Hiệu chu vi giữa hai tam giác là: $%s - %s = %s\\text{ (cm)}$ (chính bằng hiệu hai cạnh kề $%s - %s$).\n'
        '\\end{enumEX}'
        % (ten, d0, d2, d1, d3, d0, d2, d1, d3, d0, d2, d1, d3, d0, d2, d1, d3, d0, d1, d2, d3, d0, d1, d2, d3, d1, d2, d3, d0, d1, d2, d3, d0, d0, d1, d2, d2, d3, d0, d2, d3, d0, alpha, d0, d2, d0, oa, ac, d1, d3, d1, ob, bd, d0, d2, d1, d3, ac, bd, sum_diag, d0, d1, oa, ob, ab, cv_oab, d1, d2, ob, oa, bc, cv_obc, d2, d0, oa, cv_oab, cv_obc, diff_cv, ab, bc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
