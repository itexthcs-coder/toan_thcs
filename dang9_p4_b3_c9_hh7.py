# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang9_p4_b3_c9_hh7(self):
    a, b, k, c, expr, m_vals, m_iso = random.choice([
        (4, 9, 2, -1, '2m - 1', [4, 5, 6], 5),
        (3, 7, 2, -1, '2m - 1', [3, 4, 5], 4),
        (5, 11, 2, 1, '2m + 1', [3, 4, 5, 6, 7], 5),
    ])
    diff_ab = b - a
    sum_ab = a + b
    m_str = '; '.join(str(v) for v in m_vals)
    c_iso = k * m_iso + c
    c_max = k * m_vals[-1] + c
    P_max = a + b + c_max

    noidungcauhoi = (
        'Cho ba đoạn thẳng có độ dài lần lượt là $%s\\text{ cm}$; $%s\\text{ cm}$ và $(%s)\\text{ cm}$ với $m$ là một số nguyên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các giá trị nguyên của $m$ để ba đoạn thẳng đã cho là độ dài ba cạnh của một tam giác.\n'
        '\\item Trong các giá trị tìm được ở câu a), tìm giá trị của $m$ để tam giác tạo thành là tam giác cân, và tìm giá trị của $m$ để chu vi tam giác đạt giá trị lớn nhất (tính chu vi đó).\n'
        '\\end{enumEX}'
        % (a, b, expr)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để ba đoạn thẳng lập thành ba cạnh của một tam giác, độ dài cạnh thứ ba $(%s)$ phải thỏa mãn:\\\\\\\\\n'
        '$%s - %s < %s < %s + %s \\Leftrightarrow %s < %s < %s$.\\\\\n'
        'Giải bất đẳng thức trên với $m \\in \\mathbb{Z}$ thu được $m \\in \\{%s\\}$.\n'
        '\\item Để tam giác tạo thành là tam giác cân thì cạnh thứ ba $(%s)$ phải bằng $%s$ hoặc bằng $%s$:\\\\\\\\\n'
        'Trong tập $m \\in \\{%s\\}$, khi $m = %s$ thì cạnh thứ ba bằng $%s\\text{ cm}$, lập thành tam giác cân có ba cạnh $%s; %s; %s\\text{ cm}$.\\\\\n'
        'Chu vi tam giác lớn nhất khi độ dài cạnh thứ ba lớn nhất, tức ứng với $m = %s$, khi đó cạnh thứ ba dài $%s\\text{ cm}$ và chu vi bằng $%s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (expr, b, a, expr, b, a, diff_ab, expr, sum_ab, m_str,
           expr, a, b, m_str, m_iso, c_iso, a, b, c_iso,
           m_vals[-1], c_max, a, b, c_max, P_max)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
