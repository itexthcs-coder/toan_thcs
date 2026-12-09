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

def bt_dang2_p4_b1_c6_ds7(self):
    # Dạng 2: Tìm x trong tỉ lệ thức đưa về phương trình bậc hai cơ bản
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([4, 6, 8, 9])
        sq = k * k
        # Tách sq thành tích 2 số nguyên dương khác nhau
        uoc = [i for i in range(2, sq) if sq % i == 0 and i != k]
        m = random.choice(uoc)
        n = sq // m
        a = random.choice([i for i in range(-8, 9) if i != 0])
        
        sign_a = '+' if a > 0 else '-'
        bieu_thuc = 'x %s %s' % (sign_a, abs(a))
        
        x1 = k - a
        x2 = -k - a
        sign_a_chuyen = '-' if a > 0 else '+'

        noidungcauhoi = ('''Tìm tất cả các giá trị của số hữu tỉ $x$ thỏa mãn tỉ lệ thức: $\\frac{%s}{%s} = \\frac{%s}{%s}$.'''
                         % (bieu_thuc, m, n, bieu_thuc))

        loigiai = ('''Điều kiện: $%s \\neq 0 \\Leftrightarrow x \\neq %s$.\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta có:\\*
$(%s) \\cdot (%s) = %s \\cdot %s$\\*
$(%s)^2 = %s$\\*
$(%s)^2 = %s^2$\\*
Suy ra $%s = %s$ hoặc $%s = -%s$.\\*
\\begin{enumEX}[a)]{1}
\\item Trường hợp 1: $%s = %s \\Rightarrow x = %s %s %s = %s$ (thỏa mãn điều kiện).
\\item Trường hợp 2: $%s = -%s \\Rightarrow x = -%s %s %s = %s$ (thỏa mãn điều kiện).
\\end{enumEX}
Vậy $x \\in \\{%s; %s\\}$.'''
                   % (bieu_thuc, -a,
                      bieu_thuc, bieu_thuc, m, n,
                      bieu_thuc, sq,
                      bieu_thuc, k,
                      bieu_thuc, k, bieu_thuc, k,
                      bieu_thuc, k, k, sign_a_chuyen, abs(a), x1,
                      bieu_thuc, k, k, sign_a_chuyen, abs(a), x2,
                      x1, x2))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
