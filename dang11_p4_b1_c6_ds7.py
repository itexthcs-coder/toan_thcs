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

def bt_dang11_p4_b1_c6_ds7(self):
    # Dạng 11: Tìm cặp số nguyên (x; y) thỏa mãn tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # (x + a)/m = n/(y + b) => (x + a)(y + b) = m * n
        m_n_pairs = [(2, 3), (3, 2), (2, 5), (5, 2), (3, 4), (4, 3), (2, 7), (7, 2)]
        m, n = random.choice(m_n_pairs)
        tich = m * n
        a = random.choice([i for i in range(-5, 6) if i != 0])
        b = random.choice([i for i in range(-5, 6) if i != 0])
        
        sign_a = '+' if a > 0 else '-'
        sign_b = '+' if b > 0 else '-'
        bt_x = 'x %s %s' % (sign_a, abs(a))
        bt_y = 'y %s %s' % (sign_b, abs(b))
        
        # Các ước của tich (là tích 2 số nguyên tố phân biệt nên có đúng 8 ước)
        uoc_duong = [i for i in range(1, tich + 1) if tich % i == 0]
        tat_ca_uoc = [-u for u in reversed(uoc_duong)] + uoc_duong
        
        rows = []
        nghiem = []
        for u1 in tat_ca_uoc:
            u2 = tich // u1
            xv = u1 - a
            yv = u2 - b
            rows.append('$%s$ & $%s$ & $%s$ & $%s$' % (u1, u2, xv, yv))
            nghiem.append('(%s; %s)' % (xv, yv))
            
        bang_str = ' \\\\\n\\hline\n'.join(rows)
        nghiem_str = '; '.join(nghiem)

        noidungcauhoi = ('''Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn tỉ lệ thức: $\\frac{%s}{%s} = \\frac{%s}{%s}$.'''
                         % (bt_x, m, n, bt_y))

        loigiai = ('''Điều kiện: $%s \\neq 0 \\Leftrightarrow y \\neq %s$.\\*
Áp dụng tính chất cơ bản của tỉ lệ thức $\\frac{A}{B} = \\frac{C}{D} \\Rightarrow A \\cdot D = B \\cdot C$, ta có:\\*
$(%s)(%s) = %s \\cdot %s = %s$.\\*
Vì $x, y \\in \\mathbb{Z}$ nên $(%s)$ và $(%s)$ là các ước nguyên của $%s$. Ta có bảng giá trị sau:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
$%s$ & $%s$ & $x$ & $y$ \\\\
\\hline
%s \\\\
\\hline
\\end{tabular}
\\end{center}
Tất cả các giá trị $y$ tìm được đều thỏa mãn điều kiện $y \\neq %s$.\\*
Vậy các cặp số nguyên $(x; y)$ cần tìm là: $\\{%s\\}$.'''
                   % (bt_y, -b,
                      bt_x, bt_y, m, n, tich,
                      bt_x, bt_y, tich,
                      bt_x, bt_y, bang_str,
                      -b, nghiem_str))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
