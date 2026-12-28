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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang20_p4_b5_c6_ds6(self):
    # Dạng 20 (Ứng dụng): Chiếc bánh nướng cắt 4 phần phân số không bằng nhau (mở rộng 6.41, TikZ)
    configs = [
        (Fraction(1, 10), Fraction(2, 10), Fraction(3, 10), Fraction(4, 10), 10),
        (Fraction(1, 12), Fraction(2, 12), Fraction(4, 12), Fraction(5, 12), 12),
        (Fraction(1, 8), Fraction(1, 8), Fraction(2, 8), Fraction(4, 8), 8)
    ]
    p1, p2, p3, p4, base_d = random.choice(configs)
    W = base_d * random.choice([50, 60, 80, 100])
    w1 = int(W * p1)
    w2 = int(W * p2)
    w3 = int(W * p3)
    w4 = int(W * p4)
    w_an = w1 + w2
    w_binh = w4
    w_rem = W - w_an - w_binh

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.4,3.2);\n'
        '\\draw[line width=1pt] (3.0,0) -- (3.0,3.2);\n'
        '\\draw[line width=1pt] (0,1.5) -- (3.0,1.5);\n'
        '\\draw[line width=1pt] (1.45,1.5) -- (1.45,3.2);\n'
        '\\node[align=center] at (0.725,2.35) {P1\\\\($%s$)};\n'
        '\\node[align=center] at (2.225,2.35) {P2\\\\($%s$)};\n'
        '\\node[align=center] at (1.5,0.75) {Phần 3\\\\($%s$)};\n'
        '\\node[align=center] at (4.7,1.6) {Phần 4\\\\($%s$)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (fmt_num(p1), fmt_num(p2), fmt_num(p3), fmt_num(p4))

    noidungcauhoi = ('''Một chiếc bánh nướng hình chữ nhật được cắt thành $4$ phần P1, P2, Phần 3, Phần 4 có tỉ lệ so với cả chiếc bánh lần lượt là $%s$; $%s$; $%s$ và $%s$ (như hình vẽ). Biết phần P1 cân nặng $%s\\text{ g}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính tổng khối lượng cả chiếc bánh nướng và khối lượng của mỗi phần P2, Phần 3, Phần 4.
\\item Bạn An ăn hai phần P1 và P2, bạn Bình ăn Phần 4. Hỏi tổng khối lượng bánh hai bạn đã ăn là bao nhiêu gam và phần bánh còn lại nặng bao nhiêu gam?
\\end{enumEX}''' % (
        fmt_num(p1), fmt_num(p2), fmt_num(p3), fmt_num(p4), w1, tikz
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì phần P1 chiếm $%s$ chiếc bánh và nặng $%s\\text{ g}$ nên cả chiếc bánh nặng:\\\\
$%s : %s = %s\\text{ (g)}$.\\\\
Khối lượng từng phần còn lại là:\\\\
Phần P2 nặng $%s \\cdot %s = %s\\text{ g}$; Phần 3 nặng $%s \\cdot %s = %s\\text{ g}$; Phần 4 nặng $%s \\cdot %s = %s\\text{ g}$.
\\item Tổng khối lượng bánh An và Bình đã ăn là: $%s + %s + %s = %s\\text{ (g)}$.\\\\
Phần bánh còn lại (Phần 3) nặng $%s - %s = %s\\text{ (g)}$.
\\end{enumEX}''' % (
        fmt_num(p1), w1, w1, fmt_num(p1), W,
        W, fmt_num(p2), w2, W, fmt_num(p3), w3, W, fmt_num(p4), w4,
        w1, w2, w4, w_an + w_binh,
        W, w_an + w_binh, w_rem
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
