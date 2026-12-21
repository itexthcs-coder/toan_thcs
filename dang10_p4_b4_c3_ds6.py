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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang10_p4_b4_c3_ds6(self):
    p = random.choice([3, 5, 7])
    a = random.randint(2, 6)
    b = random.randint(1, 5)
    # Factors (u, v) of -p: (1, -p), (-1, p), (p, -1), (-p, 1)
    cases = [(1, -p), (-1, p), (p, -1), (-p, 1)]
    sol_pairs = [(u + a, v - b) for (u, v) in cases]
    sums = [x_v + y_v for (x_v, y_v) in sol_pairs]
    max_s = max(sums)
    best_pair = sol_pairs[sums.index(max_s)]

    noidungcauhoi = (
        "Xét phương trình tìm các cặp số nguyên $(x; y)$ thỏa mãn $(x - %s) \\cdot (y + %s) = -%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $%s$ là số nguyên tố, hãy liệt kê các cặp ước nguyên trái dấu của $%s$ có tích bằng $-%s$ và lập bảng tìm tất cả $4$ cặp số nguyên $(x; y)$ thỏa mãn.\n"
        "\\item Trong các cặp vừa tìm được, cặp $(x; y)$ nào có tổng $x + y$ đạt giá trị lớn nhất? Tính giá trị lớn nhất đó.\n"
        "\\end{enumEX}"
        % (a, b, p, p, p, p)
    )

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|c|c|}\n"
        "\\hline\n"
        "$x - %s$ & $1$ & $-1$ & $%s$ & $-%s$ \\\\\n"
        "\\hline\n"
        "$y + %s$ & $-%s$ & $%s$ & $-1$ & $1$ \\\\\n"
        "\\hline\n"
        "$x$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$y$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}"
        % (a, p, p, b, p, p,
           sol_pairs[0][0], sol_pairs[1][0], sol_pairs[2][0], sol_pairs[3][0],
           sol_pairs[0][1], sol_pairs[1][1], sol_pairs[2][1], sol_pairs[3][1])
    )
    loigiai = (
        ("\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $x, y \\in \\mathbb{Z}$ nên $x - %s$ và $y + %s$ là hai ước nguyên trái dấu của $-%s$.\\\\"
        "Ta có bảng giá trị tương ứng:\\\\"
        + tbl + "\n"
        "Vậy có $4$ cặp số nguyên $(x; y)$ là $(%s; %s)$, $(%s; %s)$, $(%s; %s)$, $(%s; %s)$.\n"
        "\\item Tính tổng $x + y$ ở từng cặp ta lần lượt được: $%s$; $%s$; $%s$; $%s$.\\\\"
        "Vậy cặp có tổng lớn nhất là $(%s; %s)$ với giá trị lớn nhất $x + y = %s$."
        "\n\\end{enumEX}")
        % (a, b, p,
           sol_pairs[0][0], sol_pairs[0][1], sol_pairs[1][0], sol_pairs[1][1],
           sol_pairs[2][0], sol_pairs[2][1], sol_pairs[3][0], sol_pairs[3][1],
           sums[0], sums[1], sums[2], sums[3],
           best_pair[0], best_pair[1], max_s)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
