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


def bt_dang18_p4_b1_c1_ds6(self):
    only_T = random.randint(10, 15)
    both = random.randint(4, 8)
    only_V = random.randint(8, 13)
    none_c = random.randint(4, 7)
    nT = only_T + both
    nV = only_V + both
    it_nhat_1 = only_T + both + only_V
    chi_1 = only_T + only_V
    si_so = it_nhat_1 + none_c

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.6,2.8);\n'
        '\\draw[line width=1pt] (2.0,1.35) ellipse (1.6 and 1.0);\n'
        '\\draw[line width=1pt] (3.8,1.35) ellipse (1.6 and 1.0);\n'
        '\\node at (1.2,1.35) {$%s$ HS};\n'
        '\\node at (2.9,1.35) {$%s$ HS};\n'
        '\\node at (4.6,1.35) {$%s$ HS};\n'
        '\\node at (5.9,0.5) {$%s$ HS};\n'
        '\\node[above] at (1.3,2.35) {$A$ (Toán)};\n'
        '\\node[above] at (4.5,2.35) {$B$ (Văn)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(only_T), str(both), str(only_V), str(none_c))
    )

    noidungcauhoi = (
        """Sơ đồ Ven dưới đây thống kê việc đăng kí câu lạc bộ của học sinh lớp $6$A vào tập hợp $A$ (CLB Toán) và tập hợp $B$ (CLB Văn), trong đó vùng bên ngoài hai vòng tròn ghi số học sinh không tham gia câu lạc bộ nào:
%s
\\begin{enumEX}[a)]{1}
\\item Tính số học sinh tham gia CLB Toán ($A$), số học sinh tham gia CLB Văn ($B$) và số học sinh tham gia ít nhất một trong hai CLB trên.
\\item Tính số học sinh chỉ tham gia đúng một CLB và tính tổng sĩ số học sinh của lớp $6$A.
\\end{enumEX}"""
        % tikz
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Quan sát sơ đồ Ven, ta có:
\\begin{itemize}
\\item Số học sinh tham gia CLB Toán ($A$) là: $%s + %s = %s$ (học sinh).
\\item Số học sinh tham gia CLB Văn ($B$) là: $%s + %s = %s$ (học sinh).
\\item Số học sinh tham gia ít nhất một trong hai CLB là: $%s + %s + %s = %s$ (học sinh).
\\end{itemize}
\\item Các số liệu còn lại:
\\begin{itemize}
\\item Số học sinh chỉ tham gia đúng một CLB (hoặc chỉ Toán, hoặc chỉ Văn) là: $%s + %s = %s$ (học sinh).
\\item Tổng sĩ số học sinh lớp $6$A là: $%s + %s = %s$ (học sinh).
\\end{itemize}
\\end{enumEX}"""
        % (str(only_T), str(both), str(nT),
           str(only_V), str(both), str(nV),
           str(only_T), str(both), str(only_V), str(it_nhat_1),
           str(only_T), str(only_V), str(chi_1),
           str(it_nhat_1), str(none_c), str(si_so))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
