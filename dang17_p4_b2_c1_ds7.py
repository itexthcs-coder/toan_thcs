# -*- coding: utf-8 -*-
"""
Created on Fri Dec 04 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_dec(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
    elif isinstance(val, float):
        s = format(Decimal(str(val)).normalize(), 'f')
    else:
        s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_frac(f):
    f = frac(f)
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return "\\dfrac{-%d}{%d}" % (-f.numerator, f.denominator)
    return "\\dfrac{%d}{%d}" % (f.numerator, f.denominator)

def fmt_mixed(f):
    f = frac(f)
    sign = "-" if f < 0 else ""
    af = abs(f)
    q = af.numerator // af.denominator
    r = af.numerator % af.denominator
    if q == 0:
        return fmt_frac(f)
    if r == 0:
        return "%s%d" % (sign, q)
    return "%s%d\\dfrac{%d}{%d}" % (sign, q, r, af.denominator)

def bt_dang17_p4_b2_c1_ds7(self):
    # Dạng 17: Bài toán Địa lý – Hải dương học (Độ cao so với mực nước biển)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        h0 = Decimal(random.choice(['-185.4', '-210.5', '-164.8', '-192.6']))
        v_up = Decimal(random.choice(['1.4', '1.6', '1.8']))
        t_up = random.choice([40, 45, 50])
        
        v_down = Decimal(random.choice(['2.25', '2.5', '1.75']))
        num_min = random.choice([3, 4])
        t_down = num_min * 12
        
        d_up = v_up * Decimal(t_up)
        d_down = v_down * Decimal(t_down)
        h_final = h0 + d_up - d_down
        
        noidungcauhoi = (
            "Một tàu ngầm khảo sát đại dương đang ở vị trí $A$ có độ cao $%s\\text{ m}$ so với mực nước biển. Để tránh một rặng san hô ngầm, tàu cho nổi thẳng đứng lên vị trí $B$ với vận tốc $%s\\text{ m/giây}$ trong $%d\\text{ giây}$. Sau đó, tàu tiếp tục lặn thẳng đứng xuống vị trí $C$ trong $\\dfrac{%d}{5}$ phút với vận tốc $%s\\text{ m/giây}$ (minh họa như hình vẽ). Xác định độ cao của tàu ngầm tại vị trí $C$ so với mực nước biển.\\*\n"
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (M1) at (-2.5,0);\n"
            "\\coordinate (M2) at (3.5,0);\n"
            "\\coordinate (A) at (0,-2.2);\n"
            "\\coordinate (B) at (1.5,-1.1);\n"
            "\\coordinate (C) at (2.8,-2.7);\n"
            "\\draw[line width=1pt] (M1)--(M2);\n"
            "\\draw[line width=1pt, dashed] (O)--(A) (1.5,0)--(B) (2.8,0)--(C);\n"
            "\\draw[line width=1pt, ->] (A)--(B);\n"
            "\\draw[line width=1pt, ->] (B)--(C);\n"
            "\\fill (O) circle (1pt) node[above] {$0\\text{ m}$ (Mực nước biển)};\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
            % (fmt_dec(h0), fmt_dec(v_up), t_up, num_min, fmt_dec(v_down))
        )
        
        loigiai = (
            "- Quãng đường tàu ngầm nổi lên từ $A$ đến $B$ trong $%d\\text{ giây}$ là:\\*\n"
            "$%s \\cdot %d = %s\\text{ (m)}$.\\*\n"
            "- Đổi thời gian tàu lặn từ $B$ xuống $C$: $\\dfrac{%d}{5}\\text{ phút} = \\dfrac{%d}{5} \\cdot 60 = %d\\text{ giây}$.\\*\n"
            "- Quãng đường tàu ngầm lặn sâu xuống thêm là:\\*\n"
            "$%s \\cdot %d = %s\\text{ (m)}$.\\*\n"
            "- Độ cao của tàu ngầm tại vị trí $C$ so với mực nước biển là:\\*\n"
            "$%s + %s - %s = %s\\text{ (m)}$."
            % (t_up, fmt_dec(v_up), t_up, fmt_dec(d_up),
               num_min, num_min, t_down,
               fmt_dec(v_down), t_down, fmt_dec(d_down),
               fmt_dec(h0), fmt_dec(d_up), fmt_dec(d_down), fmt_dec(h_final))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang17_p4_b2_c1_ds7(None))
