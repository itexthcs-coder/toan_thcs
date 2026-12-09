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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang4_p4_b1_c6_ds7(self):
    # Dạng 4: Tìm x chứa dấu giá trị tuyệt đối trong tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3, 4, 5])
        b = random.choice([i for i in range(-9, 10) if i != 0])
        m = random.choice([2, 4, 6, 8])
        c = random.choice([3, 5, 7, 9])
        d = 2
        
        # |ax + b| / m = c / d => |ax + b| = (m * c) // d
        vp = (m * c) // d
        sign_b = '+' if b > 0 else '-'
        sign_b_chuyen = '-' if b > 0 else '+'
        
        bieu_thuc = '%sx %s %s' % (a, sign_b, abs(b))
        x1 = frac(vp - b, a)
        x2 = frac(-vp - b, a)
        
        def to_tex(fr):
            if fr.denominator == 1:
                return str(fr.numerator)
            elif fr.numerator < 0:
                return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
            return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

        noidungcauhoi = ('''Tìm tất cả các số hữu tỉ $x$ thỏa mãn tỉ lệ thức: $\\frac{|%s|}{%s} = \\frac{%s}{%s}$.'''
                         % (bieu_thuc, m, c, d))

        loigiai = ('''Từ tỉ lệ thức $\\frac{|%s|}{%s} = \\frac{%s}{%s}$, áp dụng tính chất tỉ lệ thức ta có:\\*
$|%s| = \\frac{%s \\cdot %s}{%s} = %s$.\\*
Vì $|%s| = %s > 0$ nên ta xét hai trường hợp:\\*
\\begin{enumEX}[a)]{1}
\\item Trường hợp 1: $%s = %s \\Rightarrow %sx = %s %s %s = %s \\Rightarrow x = %s$.
\\item Trường hợp 2: $%s = -%s \\Rightarrow %sx = -%s %s %s = %s \\Rightarrow x = %s$.
\\end{enumEX}
Vậy $x \\in \\{%s; %s\\}$.'''
                   % (bieu_thuc, m, c, d,
                      bieu_thuc, m, c, d, vp,
                      bieu_thuc, vp,
                      bieu_thuc, vp, a, vp, sign_b_chuyen, abs(b), vp - b, to_tex(x1),
                      bieu_thuc, vp, a, vp, sign_b_chuyen, abs(b), -vp - b, to_tex(x2),
                      to_tex(x1), to_tex(x2)))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
