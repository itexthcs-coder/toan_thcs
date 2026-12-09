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

def bt_dang1_p4_b1_c6_ds7(self):
    # Dạng 1: Tìm x khi biến xuất hiện ở cả hai vế (dạng phân thức bậc nhất)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.choice([i for i in range(-6, 7) if i not in [0, 1, -1]])
            c = random.choice([i for i in range(-6, 7) if i not in [0, 1, -1]])
            b = random.choice([i for i in range(-9, 10) if i != 0])
            d = random.choice([i for i in range(-9, 10) if i != 0])
            m = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
            n = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
            if m != n and (a * n - c * m) != 0 and (b * n - d * m) != 0:
                break
        
        sign_b = '+' if b > 0 else '-'
        sign_d = '+' if d > 0 else '-'
        
        tu1 = '%sx %s %s' % (a, sign_b, abs(b))
        tu2 = '%sx %s %s' % (c, sign_d, abs(d))
        
        vt1 = a * n
        vt2 = b * n
        vp1 = c * m
        vp2 = d * m
        
        he_so_x = vt1 - vp1
        hang_so = vp2 - vt2
        kq = frac(hang_so, he_so_x)
        if kq.denominator == 1:
            kq_str = str(kq.numerator)
        elif kq.numerator < 0:
            kq_str = '-\\frac{%s}{%s}' % (abs(kq.numerator), kq.denominator)
        else:
            kq_str = '\\frac{%s}{%s}' % (kq.numerator, kq.denominator)
            
        sign_vt2 = '+' if vt2 > 0 else '-'
        sign_vp2 = '+' if vp2 > 0 else '-'
        sign_vp1_chuyen = '-' if vp1 > 0 else '+'
        sign_vt2_chuyen = '-' if vt2 > 0 else '+'

        noidungcauhoi = ('''Tìm số hữu tỉ $x$, biết: $\\frac{%s}{%s} = \\frac{%s}{%s}$.'''
                         % (tu1, m, tu2, n))

        loigiai = ('''Áp dụng tính chất cơ bản của tỉ lệ thức $\\frac{A}{B} = \\frac{C}{D} \\Rightarrow A \\cdot D = B \\cdot C$, ta có:\\*
$(%s) \\cdot %s = (%s) \\cdot %s$\\*
$%sx %s %s = %sx %s %s$\\*
$%sx %s %sx = %s %s %s$\\*
$%sx = %s$\\*
$x = %s$.\\*
Vậy số hữu tỉ cần tìm là $x = %s$.'''
                   % (tu1, n, tu2, m,
                      vt1, sign_vt2, abs(vt2), vp1, sign_vp2, abs(vp2),
                      vt1, sign_vp1_chuyen, abs(vp1), vp2, sign_vt2_chuyen, abs(vt2),
                      he_so_x, hang_so,
                      kq_str, kq_str))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
