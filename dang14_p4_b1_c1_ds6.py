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


def bt_dang14_p4_b1_c1_ds6(self):
    only_A = random.randint(6, 15)
    both = random.randint(3, 8)
    only_B = random.randint(5, 14)
    nA = only_A + both
    nB = only_B + both
    n_union = only_A + both + only_B

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (1.6,1.1) ellipse (1.6 and 1.0);\n'
        '\\draw[line width=1pt] (3.4,1.1) ellipse (1.6 and 1.0);\n'
        '\\node at (0.8,1.1) {$%s$ phần tử};\n'
        '\\node at (2.5,1.1) {$%s$};\n'
        '\\node at (4.2,1.1) {$%s$ phần tử};\n'
        '\\node[left] at (0,1.1) {$A$};\n'
        '\\node[right] at (5.0,1.1) {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(only_A), str(both), str(only_B))
    )

    noidungcauhoi = (
        """Sơ đồ Ven dưới đây mô tả số lượng phần tử ở từng phần của hai tập hợp $A$ và $B$ (trong đó miền chỉ thuộc $A$ có $%s$ phần tử, miền chung $A \\cap B$ có $%s$ phần tử và miền chỉ thuộc $B$ có $%s$ phần tử):
%s
\\begin{enumEX}[a)]{1}
\\item Tính số phần tử của tập hợp $A$, số phần tử của tập hợp $B$ và số phần tử của tập hợp giao $A \\cap B$.
\\item Tính tổng số phần tử thuộc ít nhất một trong hai tập hợp $A$ hoặc $B$ và giải thích tại sao kết quả này nhỏ hơn tổng số phần tử của $A$ cộng với số phần tử của $B$.
\\end{enumEX}"""
        % (str(only_A), str(both), str(only_B), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số phần tử của từng tập hợp là:
\\begin{itemize}
\\item Tập hợp $A$ gồm miền chỉ thuộc $A$ và miền chung nên có: $%s + %s = %s$ (phần tử).
\\item Tập hợp $B$ gồm miền chỉ thuộc $B$ và miền chung nên có: $%s + %s = %s$ (phần tử).
\\item Tập hợp giao $A \\cap B$ có $%s$ phần tử.
\\end{itemize}
\\item Số phần tử thuộc ít nhất một trong hai tập hợp $A$ hoặc $B$ là:\\\\
$%s + %s + %s = %s$ (phần tử).\\\\
Nếu lấy tổng số phần tử của $A$ cộng với số phần tử của $B$, ta được $%s + %s = %s$. Kết quả thực tế nhỏ hơn $%s$ chính bằng $%s$ (số phần tử của $A \\cap B$) là vì khi cộng trực tiếp hai tập hợp, $%s$ phần tử chung đó bị đếm lặp $2$ lần, nên ta phải trừ đi $%s$ để có số phần tử chính xác ($%s - %s = %s$).
\\end{enumEX}"""
        % (str(only_A), str(both), str(nA),
           str(only_B), str(both), str(nB),
           str(both),
           str(only_A), str(both), str(only_B), str(n_union),
           str(nA), str(nB), str(nA + nB), str(nA + nB), str(both), str(both), str(both),
           str(nA + nB), str(both), str(n_union))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
