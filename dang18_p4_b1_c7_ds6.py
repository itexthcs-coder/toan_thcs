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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang18_p4_b1_c7_ds6(self):
    # Dạng 18 (Thực tế): Mặt cắt địa lý độ cao và độ sâu so với mực nước biển (TikZ cố định tọa độ)
    hA = random.choice([185, 224, 268])        # +18,5..+26,8 m
    nC = -random.choice([43, 47, 53])          # /5 -> -8,6..-10,6 m
    vC_100 = nC * 20
    vD_100 = -random.choice([1425, 1675, 1845]) # -14,25..-18,45 m
    vE_1000 = -random.choice([21455, 24615])    # -21,455..-24,615 m

    sA = _fmt_dec_int_p10(hA, 1)
    sC = _fmt_dec_int_p10(vC_100, 2)
    sD = _fmt_dec_int_p10(vD_100, 2)
    sE = _fmt_dec_int_p10(vE_1000, 3)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,4.4);\n'
        '\\draw[line width=1pt, dashed] (0,2.6) -- (4.8,2.6);\n'
        '\\draw[line width=1pt] (-0.15,2.6) -- (0.15,2.6);\n'
        '\\node[left=4pt] at (-0.15,2.6) {$0\\text{ m}$};\n'
        '\\fill (1.8,3.8) circle (1.5pt) node[right=4pt] {$A$ (Vách đá: $+%s\\text{ m}$)};\n'
        '\\fill (1.8,2.6) circle (1.5pt) node[above right=2pt] {$B$ (Mặt biển: $0\\text{ m}$)};\n'
        '\\fill (1.8,1.9) circle (1.5pt) node[right=4pt] {$C$ (Rặng san hô: $\\dfrac{%s}{5}\\text{ m}$)};\n'
        '\\fill (1.8,1.1) circle (1.5pt) node[right=4pt] {$D$ (Thợ lặn: $%s\\text{ m}$)};\n'
        '\\fill (1.8,0.4) circle (1.5pt) node[right=4pt] {$E$ (Tàu ngầm: $%s\\text{ m}$)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sA, nC, sD, sE)

    noidungcauhoi = ('''Quan sát sơ đồ mặt cắt đo độ cao so với mực nước biển ($0\\text{ m}$) của năm vị trí $A, B, C, D, E$ dưới đây:\n%s
\\begin{enumEX}[a)]{1}
\\item Viết độ cao của cả năm vị trí dưới dạng số thập phân và nêu rõ những vị trí nào nằm dưới mực nước biển.
\\item Sắp xếp các vị trí dưới mực nước biển theo thứ tự từ nông nhất (gần mặt biển nhất) đến sâu nhất (xa mặt biển nhất).
\\end{enumEX}''' % tikz)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi độ cao vị trí $C$: $\\dfrac{%s}{5} = \\dfrac{%s}{10} = %s\\text{ m}$.\\\\
Vậy độ cao năm vị trí $A, B, C, D, E$ lần lượt là: $%s\\text{ m}$; $0\\text{ m}$; $%s\\text{ m}$; $%s\\text{ m}$; $%s\\text{ m}$.\\\\
Các vị trí nằm dưới mực nước biển (có độ cao âm) gồm $C, D, E$.
\\item Xét các số đối dương biểu diễn độ sâu: $%s < %s < %s$.\\\\
Suy ra $%s > %s > %s$, do đó thứ tự từ nông nhất đến sâu nhất là: $C$ (rặng san hô), $D$ (thợ lặn), $E$ (tàu ngầm).
\\end{enumEX}''' % (
        nC, vC_100 // 10, sC, sA, sC, sD, sE,
        sC[1:], sD[1:], sE[1:], sC, sD, sE
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
