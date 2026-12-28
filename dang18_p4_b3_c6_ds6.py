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

def bt_dang18_p4_b3_c6_ds6(self):
    # Dạng 18: Bài toán thời gian biểu trong 1 ngày 24 giờ (TikZ thanh tỉ lệ)
    cfgs = [
        (Fraction(1, 3), Fraction(1, 24), Fraction(7, 16)),
        (Fraction(1, 3), Fraction(1, 12), Fraction(3, 8)),
        (Fraction(1, 4), Fraction(1, 12), Fraction(5, 12)),
        (Fraction(5, 24), Fraction(1, 8), Fraction(5, 12))
    ]
    f_sch, f_ext, f_slp = random.choice(cfgs)
    f_study = f_sch + f_ext
    f_used = f_study + f_slp
    f_pers = Fraction(1, 1) - f_used
    h_pers = f_pers * 24
    h_pers_str = str(h_pers.numerator) if h_pers.denominator == 1 else '%s,%s' % (h_pers.numerator // h_pers.denominator, 5)
    h_study = (f_study * 24).numerator

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!22] (0,0) rectangle (2.6,1.0);\n'
        '\\fill[black!10] (2.6,0) rectangle (5.0,1.0);\n'
        '\\fill[black!30] (5.0,0) rectangle (8.0,1.0);\n'
        '\\draw[line width=1pt] (0,0) rectangle (10.0,1.0);\n'
        '\\draw[line width=0.8pt] (2.6,0)--(2.6,1.0) (5.0,0)--(5.0,1.0) (8.0,0)--(8.0,1.0);\n'
        '\\node at (1.3,0.5) {Học: $\\dfrac{%s}{%s}$};\n'
        '\\node at (3.8,0.5) {Ngoại khóa};\n'
        '\\node at (6.5,0.5) {Ăn, ngủ: $\\dfrac{%s}{%s}$};\n'
        '\\node at (9.0,0.5) {Cá nhân};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (f_sch.numerator, f_sch.denominator, f_slp.numerator, f_slp.denominator)
    )

    noidungcauhoi = ('''Bạn Mai nhẩm tính thời gian biểu của mình trong một ngày ($24$ giờ) thì thấy: $\\dfrac{%s}{%s}$ thời gian dành cho việc học ở trường, $\\dfrac{%s}{%s}$ thời gian dành cho các hoạt động ngoại khóa, $\\dfrac{%s}{%s}$ thời gian dành cho hoạt động ăn, ngủ; còn lại là thời gian dành cho các công việc cá nhân khác (như sơ đồ minh họa):
%s
\\begin{enumEX}[a)]{1}
\\item Mai đã dành bao nhiêu phần thời gian trong ngày cho việc học ở trường và hoạt động ngoại khóa? Thời gian đó tương ứng bao nhiêu giờ?
\\item Mai đã dành bao nhiêu phần thời gian trong ngày cho các công việc cá nhân khác (và bằng bao nhiêu giờ)?
\\end{enumEX}''' % (f_sch.numerator, f_sch.denominator, f_ext.numerator, f_ext.denominator, f_slp.numerator, f_slp.denominator, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Phần thời gian trong ngày bạn Mai dành cho việc học ở trường và hoạt động ngoại khóa là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (thời gian trong ngày).\\\\
Số giờ tương ứng trong một ngày ($24$ giờ) là: $\\dfrac{%s}{%s} \\cdot 24 = %s$ (giờ).
\\item Phần thời gian dành cho các công việc cá nhân khác chiếm:\\\\
$1 - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = 1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (thời gian trong ngày).\\\\
Số giờ dành cho các công việc cá nhân khác là: $\\dfrac{%s}{%s} \\cdot 24 = %s$ (giờ).
\\end{enumEX}''' % (
        f_sch.numerator, f_sch.denominator, f_ext.numerator, f_ext.denominator, f_study.numerator, f_study.denominator,
        f_study.numerator, f_study.denominator, h_study,
        f_study.numerator, f_study.denominator, f_slp.numerator, f_slp.denominator, f_used.numerator, f_used.denominator, f_pers.numerator, f_pers.denominator,
        f_pers.numerator, f_pers.denominator, h_pers_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
