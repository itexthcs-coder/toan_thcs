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

def bt_dang19_p4_b2_c1_ds7(self):
    # Dạng 19: Bài toán Hóa học – Pha chế dung dịch theo nồng độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m_dd, k, m_add = random.choice([
            (240, 8, 60),
            (320, 8, 80),
            (180, 6, 70),
            (360, 9, 40)
        ])
        m_salt = m_dd // k
        m_new = m_dd + m_add
        ratio = frac(m_salt, m_new)
        pct = Decimal(m_salt * 100) / Decimal(m_new)
        
        noidungcauhoi = (
            "Trong phòng thí nghiệm, bạn Lan có một cốc đựng $%d\\text{ g}$ dung dịch nước muối có khối lượng muối chiếm $\\dfrac{1}{%d}$ tổng khối lượng dung dịch. Bạn Lan đổ thêm vào cốc $%d\\text{ g}$ nước nguyên chất và khuấy đều (như sơ đồ minh họa). Hãy tính tỉ số phần trăm khối lượng muối có trong dung dịch mới sau khi pha loãng.\\*\n"
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\draw[line width=1pt] (0,2) -- (0,0) -- (1.6,0) -- (1.6,2);\n"
            "\\draw[line width=1pt, dashed] (0,1.1) -- (1.6,1.1);\n"
            "\\node[below] at (0.8,-0.1) {$%d\\text{ g}$ dung dịch};\n"
            "\\draw[line width=1pt, ->] (2.0,1.0) -- (3.2,1.0) node[midway, above] {$+%d\\text{ g}$ nước};\n"
            "\\draw[line width=1pt] (3.6,2) -- (3.6,0) -- (5.2,0) -- (5.2,2);\n"
            "\\draw[line width=1pt, dashed] (3.6,1.6) -- (5.2,1.6);\n"
            "\\node[below] at (4.4,-0.1) {Dung dịch mới};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
            % (m_dd, k, m_add, m_dd, m_add)
        )
        
        loigiai = (
            "- Khối lượng muối nguyên chất có trong cốc ban đầu là:\\*\n"
            "$%d \\cdot \\dfrac{1}{%d} = %d\\text{ (g)}$.\\*\n"
            "- Tổng khối lượng dung dịch nước muối sau khi đổ thêm nước nguyên chất là:\\*\n"
            "$%d + %d = %d\\text{ (g)}$.\\*\n"
            "- Tỉ số phần trăm khối lượng muối có trong dung dịch mới là:\\*\n"
            "$\\dfrac{%d}{%d} = %s = %s\\%%$."
            % (m_dd, k, m_salt,
               m_dd, m_add, m_new,
               m_salt, m_new, fmt_frac(ratio), fmt_dec(pct))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang19_p4_b2_c1_ds7(None))
