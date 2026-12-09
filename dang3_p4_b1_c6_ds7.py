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

def bt_dang3_p4_b1_c6_ds7(self):
    # Dạng 3: Tìm x thông qua biến đổi số thập phân vô hạn tuần hoàn và hỗn số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1 = random.choice([1, 2, 4, 5, 7, 8]) # 0,(d1) = d1/9
        d2 = random.choice([1, 2, 4, 5, 7, 8]) # 0,(d2) = d2/9
        nguyen = random.choice([1, 2, 3])
        tu_hs = random.choice([1, 2, 3])
        mau_hs = random.choice([4, 5])
        
        tp_list = [(1.5, frac(3, 2), '1,5'), (2.5, frac(5, 2), '2,5'), (0.5, frac(1, 2), '0,5'), (1.25, frac(5, 4), '1,25')]
        _, f_tp, str_tp = random.choice(tp_list)
        
        f_d1 = frac(d1, 9)
        f_d2 = frac(d2, 9)
        f_hs = frac(nguyen * mau_hs + tu_hs, mau_hs)
        
        # (x + f_d1) / f_hs = f_d2 / f_tp  => x + f_d1 = (f_hs * f_d2) / f_tp
        vp = (f_hs * f_d2) / f_tp
        kq = vp - f_d1
        
        def to_tex(fr):
            if fr.denominator == 1:
                return str(fr.numerator)
            elif fr.numerator < 0:
                return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
            return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

        noidungcauhoi = ('''Tìm số hữu tỉ $x$, biết: $\\dfrac{x + 0,(%s)}{%s\\frac{%s}{%s}} = \\dfrac{0,(%s)}{%s}$.'''
                         % (d1, nguyen, tu_hs, mau_hs, d2, str_tp))

        loigiai = ('''Đổi các số thập phân và hỗn số về dạng phân số tối giản:\\*
$0,(%s) = %s$; $%s\\frac{%s}{%s} = %s$; $0,(%s) = %s$; $%s = %s$.\\*
Khi đó tỉ lệ thức đã cho trở thành:\\*
$\\dfrac{x + %s}{%s} = \\dfrac{%s}{%s}$\\*
Áp dụng tính chất của tỉ lệ thức, ta suy ra:\\*
$x + %s = \\dfrac{%s \\cdot %s}{%s} = %s$\\*
$x = %s - %s = %s$.\\*
Vậy $x = %s$.'''
                   % (d1, to_tex(f_d1), nguyen, tu_hs, mau_hs, to_tex(f_hs), d2, to_tex(f_d2), str_tp, to_tex(f_tp),
                      to_tex(f_d1), to_tex(f_hs), to_tex(f_d2), to_tex(f_tp),
                      to_tex(f_d1), to_tex(f_hs), to_tex(f_d2), to_tex(f_tp), to_tex(vp),
                      to_tex(vp), to_tex(f_d1), to_tex(kq), to_tex(kq)))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
