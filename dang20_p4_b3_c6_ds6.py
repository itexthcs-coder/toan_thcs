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

def bt_dang20_p4_b3_c6_ds6(self):
    # Dạng 20: Tính kích thước, chu vi, chiều dài hàng rào có cổng và chi phí làm hàng rào (TikZ)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6], 2)
        if math.lcm(b1, b2) > 20:
            continue
        L_int = random.randint(9, 13)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, 2 * b2) if math.gcd(i, b2) == 1])
        f_len = Fraction(L_int * b1 + r1, b1)
        f_diff = Fraction(a2, b2)
        f_wid = f_len - f_diff
        f_half_p = f_len + f_wid
        f_perim = 2 * f_half_p
        f_gate = random.choice([Fraction(3, 2), Fraction(5, 4), Fraction(7, 4)])
        f_fence = f_perim - f_gate
        if f_wid > 4 and f_wid.denominator > 1 and f_perim.denominator > 1 and f_fence.denominator > 1:
            break

    qf, rf = f_fence.numerator // f_fence.denominator, f_fence.numerator % f_fence.denominator
    # Don gia lam hang rao la boi cua f_fence.denominator (de ra so tien nguyen dep)
    k_cost = random.randint(max(1, 120 // f_fence.denominator), 240 // f_fence.denominator)
    unit_cost = f_fence.denominator * k_cost
    tot_cost = f_fence.numerator * k_cost

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.1pt] (0,0)--(5.2,0)--(5.2,2.8)--(0,2.8)--(0,0);\n'
        '\\draw[line width=2.2pt, white] (2.1,0)--(3.1,0);\n'
        '\\draw[line width=1pt, dashed] (2.1,0)--(3.1,0);\n'
        '\\node[above] at (2.6,2.85) {Chiều dài: $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\node[right] at (5.28,1.4) {Chiều rộng};\n'
        '\\node[below] at (2.6,-0.08) {Cổng: $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (f_len.numerator, f_len.denominator, f_gate.numerator, f_gate.denominator)
    )

    noidungcauhoi = ('''Một mảnh vườn hình chữ nhật có chiều dài bằng $\\dfrac{%s}{%s}\\text{ m}$, chiều rộng kém chiều dài $\\dfrac{%s}{%s}\\text{ m}$. Người ta làm hàng rào xung quanh mảnh vườn và chừa lại một lối cổng rộng $\\dfrac{%s}{%s}\\text{ m}$ (như hình vẽ):
%s
\\begin{enumEX}[a)]{1}
\\item Tính chiều rộng và chu vi của mảnh vườn hình chữ nhật trên (viết dưới dạng phân số tối giản).
\\item Tính chiều dài hàng rào cần làm (viết dưới dạng phân số tối giản và hỗn số dương). Biết chi phí làm mỗi mét hàng rào là $%s$ nghìn đồng, tính tổng chi phí làm hàng rào.
\\end{enumEX}''' % (f_len.numerator, f_len.denominator, f_diff.numerator, f_diff.denominator, f_gate.numerator, f_gate.denominator, tikz, unit_cost))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chiều rộng của mảnh vườn hình chữ nhật là:\\\\
$\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.\\\\
Nửa chu vi mảnh vườn là: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.\\\\
Chu vi của mảnh vườn là: $2 \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.
\\item Chiều dài hàng rào cần làm (sau khi trừ phần cổng) là:\\\\
$\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (m)}$.\\\\
Tổng chi phí làm hàng rào là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (nghìn đồng).
\\end{enumEX}''' % (
        f_len.numerator, f_len.denominator, f_diff.numerator, f_diff.denominator, f_wid.numerator, f_wid.denominator,
        f_len.numerator, f_len.denominator, f_wid.numerator, f_wid.denominator, f_half_p.numerator, f_half_p.denominator,
        f_half_p.numerator, f_half_p.denominator, f_perim.numerator, f_perim.denominator,
        f_perim.numerator, f_perim.denominator, f_gate.numerator, f_gate.denominator,
        f_fence.numerator, f_fence.denominator, qf, rf, f_fence.denominator,
        f_fence.numerator, f_fence.denominator, unit_cost, tot_cost
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
