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

def bt_dang11_p4_b2_c1_ds7(self):
    # Dạng 11: Tìm số hữu tỉ nằm giữa hai số hữu tỉ cho trước với điều kiện mẫu số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        num_target = random.choice([-6, -12])
        if num_target == -6:
            b1, b2 = 5, 7
            a1, a2 = 3, 2
            m_low, m_high = 10, 21
        else:
            b1, b2 = 5, 7
            a1, a2 = 4, 3
            m_low, m_high = 15, 28
            
        valid_x = list(range(m_low + 1, m_high))
        ans_list = ["\\dfrac{%d}{%d}" % (num_target, v) for v in valid_x]
        
        noidungcauhoi = (
            "Tìm tất cả các phân số có tử số bằng $%d$, lớn hơn $-\\dfrac{%d}{%d}$ và nhỏ hơn $-\\dfrac{%d}{%d}$."
            % (num_target, a1, b1, a2, b2)
        )
        
        loigiai = (
            "Gọi phân số cần tìm có dạng $\\dfrac{%d}{x}$ với $x \\in \\mathbb{Z}, x \\neq 0$.\\*\n"
            "Theo đề bài, ta có: $-\\dfrac{%d}{%d} < \\dfrac{%d}{x} < -\\dfrac{%d}{%d}$.\\*\n"
            "Quy đồng tử số các phân số về $%d$, ta được:\\*\n"
            "$\\dfrac{%d}{%d} < \\dfrac{%d}{x} < \\dfrac{%d}{%d}$.\\*\n"
            "Vì tử số là số nguyên âm nên phân số nào có mẫu dương lớn hơn thì phân số đó lớn hơn, suy ra: $%d < x < %d$.\\*\n"
            "Do $x \\in \\mathbb{Z}$ nên $x \\in \\{%s\\}$.\\*\n"
            "Vậy có tất cả $%d$ phân số thỏa mãn yêu cầu đề bài là: $%s$."
            % (num_target, a1, b1, num_target, a2, b2,
               num_target,
               num_target, m_low, num_target, num_target, m_high,
               m_low, m_high,
               "; ".join(str(v) for v in valid_x),
               len(valid_x), ", ".join(ans_list))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang11_p4_b2_c1_ds7(None))
