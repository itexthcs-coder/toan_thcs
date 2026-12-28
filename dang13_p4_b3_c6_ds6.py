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

def bt_dang13_p4_b3_c6_ds6(self):
    # Dạng 13: Tìm hai phân số A và B biết tổng S = A + B và hiệu D = A - B, rồi kiểm chứng
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8], 2)
        a1 = random.choice([i for i in range(1, 2 * b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        fA = Fraction(a1, b1)
        fB = Fraction(a2, b2)
        if fA <= fB:
            continue
        fS = fA + fB
        fD = fA - fB
        if fS.denominator > 1 and fD.denominator > 1:
            break

    twoA = 2 * fA
    s2A = str(twoA.numerator) if twoA.denominator == 1 else '\\dfrac{%s}{%s}' % (twoA.numerator, twoA.denominator)

    noidungcauhoi = ('''Tìm hai phân số $A$ và $B$ biết tổng của chúng là $A + B = \\dfrac{%s}{%s}$ và hiệu của chúng là $A - B = \\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Tìm các phân số tối giản $A$ và $B$.
\\item Kiểm tra lại hai giá trị vừa tìm được và tìm hiệu giữa số đối của $B$ và số đối của $A$.
\\end{enumEX}''' % (fS.numerator, fS.denominator, fD.numerator, fD.denominator))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Cộng vế theo vế hai đẳng thức đã cho:\\\\
$(A + B) + (A - B) = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} \\Rightarrow 2A = %s \\Rightarrow A = \\dfrac{%s}{%s}$.\\\\
Thay $A = \\dfrac{%s}{%s}$ vào tổng ta được:\\\\
$B = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item Kiểm tra lại:\\\\
- $A + B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (đúng).\\\\
- $A - B = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (đúng).\\\\
Số đối của $B$ là $\\dfrac{-%s}{%s}$, số đối của $A$ là $\\dfrac{-%s}{%s}$.\\\\
Hiệu cần tìm là: $\\dfrac{-%s}{%s} - \\left(\\dfrac{-%s}{%s}\\right) = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        fS.numerator, fS.denominator, fD.numerator, fD.denominator, s2A, fA.numerator, fA.denominator,
        fA.numerator, fA.denominator, fS.numerator, fS.denominator, fA.numerator, fA.denominator, fB.numerator, fB.denominator,
        fA.numerator, fA.denominator, fB.numerator, fB.denominator, fS.numerator, fS.denominator,
        fA.numerator, fA.denominator, fB.numerator, fB.denominator, fD.numerator, fD.denominator,
        fB.numerator, fB.denominator, fA.numerator, fA.denominator,
        fB.numerator, fB.denominator, fA.numerator, fA.denominator, fA.numerator, fA.denominator, fB.numerator, fB.denominator, fD.numerator, fD.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
