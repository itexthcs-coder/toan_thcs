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

def bt_dang9_p4_b1_c10_hh7(self):
    n = random.randint(4, 7)
    n3 = n ** 3
    m3 = 8
    m2 = 12 * (n - 2)
    m1 = 6 * ((n - 2) ** 2)
    m0 = (n - 2) ** 3

    noidungcauhoi = (
        '''Người ta sơn toàn bộ $6$ mặt ngoài của một khối lập phương cạnh $%s\\text{ cm}$, sau đó cắt đều thành các khối lập phương nhỏ cạnh $1\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Hỏi cắt được tất cả bao nhiêu khối lập phương nhỏ cạnh $1\\text{ cm}$? Trong đó có bao nhiêu khối được sơn $3$ mặt và bao nhiêu khối được sơn đúng $2$ mặt?
\\item Tính số khối lập phương nhỏ được sơn đúng $1$ mặt và số khối không được sơn mặt nào, rồi kiểm tra lại tổng số khối thu được.
\\end{enumEX}'''
        % str(n)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Tổng số khối lập phương nhỏ cạnh $1\\text{ cm}$ cắt được là $%s^3 = %s$ (khối).
\\begin{itemize}
\\item Các khối sơn $3$ mặt nằm ở $8$ đỉnh của khối lập phương lớn nên có $8$ khối.
\\item Các khối sơn đúng $2$ mặt nằm trên $12$ cạnh (trừ $2$ đầu mút ở đỉnh), mỗi cạnh có $%s - 2 = %s$ khối nên có $12 \\cdot %s = %s$ (khối).
\\end{itemize}
\\item Số khối còn lại gồm:
\\begin{itemize}
\\item Các khối sơn đúng $1$ mặt nằm ở phần giữa $6$ mặt, mỗi mặt có $(%s - 2)^2 = %s$ khối nên có $6 \\cdot %s = %s$ (khối).
\\item Các khối không sơn mặt nào tạo thành khối lập phương lõi cạnh $%s - 2 = %s\\text{ cm}$ nên có $%s^3 = %s$ (khối).
\\end{itemize}
Kiểm tra tổng: $8 + %s + %s + %s = %s$ (khối), đúng bằng $%s^3$.
\\end{enumEX}'''
        % (str(n), str(n3), str(n), str(n - 2), str(n - 2), str(m2), str(n), str((n - 2) ** 2), str((n - 2) ** 2), str(m1), str(n), str(n - 2), str(n - 2), str(m0), str(m2), str(m1), str(m0), str(n3), str(n))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
