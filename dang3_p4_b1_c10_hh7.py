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

def bt_dang3_p4_b1_c10_hh7(self):
    b = random.randint(3, 6)
    a = random.randint(b + 2, b + 6)
    c = random.randint(3, 7)
    s_day = a * b
    sxq = 2 * (a + b) * c
    stp = sxq + 2 * s_day
    V = a * b * c

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6)--(7.2,1.6)--(7.2,3.4)--(0,3.4)--cycle;\n'
        '\\draw[line width=1pt] (1.4,0)--(3.6,0)--(3.6,5.0)--(1.4,5.0)--cycle;\n'
        '\\draw[line width=1pt] (5.0,1.6)--(5.0,3.4);\n'
        '\\node at (0.7,2.5) {$(1)$};\n'
        '\\node at (2.5,2.5) {$(2)$};\n'
        '\\node at (4.3,2.5) {$(3)$};\n'
        '\\node at (6.1,2.5) {$(4)$};\n'
        '\\node at (2.5,4.2) {$(5)$};\n'
        '\\node at (2.5,0.8) {$(6)$};\n'
        '\\node[below] at (0.7,1.6) {$%s\\text{ cm}$};\n'
        '\\node[below] at (2.5,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (4.3,1.6) {$%s\\text{ cm}$};\n'
        '\\node[below] at (6.1,1.6) {$%s\\text{ cm}$};\n'
        '\\node[right] at (7.2,2.5) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(b), str(a), str(b), str(a), str(c))

    noidungcauhoi = (
        '''Cho hình khai triển của một hình hộp chữ nhật gồm $6$ hình chữ nhật $(1), (2), (3), (4), (5), (6)$ với các kích thước như hình vẽ dưới đây.
%s
\\begin{enumEX}[a)]{1}
\\item Khi gấp lại thành hình hộp chữ nhật, hãy cho biết các hình nào là mặt bên, các hình nào là mặt đáy, rồi tính diện tích mỗi mặt đáy và diện tích xung quanh.
\\item Tính tổng diện tích của cả hình khai triển (diện tích toàn phần) và thể tích hình hộp chữ nhật gấp được.
\\end{enumEX}'''
        % tikz_code
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Khi gấp lại, bốn hình chữ nhật $(1), (2), (3), (4)$ là bốn mặt bên, còn hai hình chữ nhật $(5)$ và $(6)$ là hai mặt đáy của hình hộp chữ nhật.\\\\
Mỗi mặt đáy có kích thước $%s\\text{ cm}$ và $%s\\text{ cm}$ nên có diện tích bằng $%s \\cdot %s = %s\\text{ cm}^2$.\\\\
Chiều cao của hình hộp chữ nhật là $%s\\text{ cm}$, do đó diện tích xung quanh bằng $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.
\\item Diện tích toàn phần của hình hộp chữ nhật (bằng diện tích cả hình khai triển) là:\\\\
$S_{\\text{tp}} = S_{\\text{xq}} + 2S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ cm}^2$.\\\\
Thể tích của hình hộp chữ nhật gấp được là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\end{enumEX}'''
        % (str(a), str(b), str(a), str(b), str(s_day), str(c), str(a), str(b), str(c), str(sxq), str(sxq), str(s_day), str(stp), str(a), str(b), str(c), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
