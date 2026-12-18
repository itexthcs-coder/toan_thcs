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

def bt_dang13_p4_b1_c10_hh7(self):
    b = random.randint(3, 8)
    d = random.randint(2, 5)
    a = b + d
    c0 = random.randint(3, 7)
    dc = random.randint(2, 4)
    c1 = c0 + dc
    ds = 2 * (a + b) * dc
    sxq0 = 2 * (a + b) * c0
    v0 = a * b * c0
    sxq1 = sxq0 + ds
    v1 = a * b * c1

    noidungcauhoi = (
        '''Một hình hộp chữ nhật có chiều cao $%s\\text{ cm}$ và chiều dài mặt đáy hơn chiều rộng mặt đáy $%s\\text{ cm}$. Khi giữ nguyên hai kích thước đáy và tăng chiều cao thêm $%s\\text{ cm}$ thì diện tích xung quanh tăng thêm $%s\\text{ cm}^2$.
\\begin{enumEX}[a)]{1}
\\item Tìm chiều dài và chiều rộng mặt đáy của hình hộp chữ nhật đó.
\\item Tính diện tích xung quanh và thể tích của hình hộp chữ nhật trước và sau khi tăng chiều cao.
\\end{enumEX}'''
        % (str(c0), str(d), str(dc), str(ds))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Khi tăng chiều cao thêm $%s\\text{ cm}$ mà giữ nguyên đáy thì phần diện tích xung quanh tăng thêm bằng chu vi đáy nhân với $%s\\text{ cm}$.\\\\
Chu vi mặt đáy là $\\dfrac{%s}{%s} = %s\\text{ cm}$, suy ra nửa chu vi mặt đáy là $a + b = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Do $a - b = %s\\text{ cm}$ nên $a = \\dfrac{%s + %s}{2} = %s\\text{ cm}$ và $b = %s - %s = %s\\text{ cm}$.
\\item Tính các đại lượng trước và sau khi tăng chiều cao ($c' = %s + %s = %s\\text{ cm}$):
\\begin{itemize}
\\item Ban đầu: $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$; $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\item Sau khi tăng: $S'_{\\text{xq}} = %s + %s = %s\\text{ cm}^2$; $V' = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\end{itemize}
\\end{enumEX}'''
        % (str(dc), str(dc), str(ds), str(dc), str(2 * (a + b)), str(2 * (a + b)), str(a + b), str(d), str(a + b), str(d), str(a), str(a + b), str(a), str(b), str(c0), str(dc), str(c1), str(a), str(b), str(c0), str(sxq0), str(a), str(b), str(c0), str(v0), str(sxq0), str(ds), str(sxq1), str(a), str(b), str(c1), str(v1))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
