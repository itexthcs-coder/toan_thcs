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

def bt_dang16_p4_b1_c6_ds7(self):
    # Dạng 16: Ứng dụng trong Trắc địa & Bản đồ học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tl1 = random.choice([20000, 25000, 50000])
        kc1_cm = random.choice([4.8, 6.4, 7.2, 8.0, 9.6])
        ti_so_thu = random.choice([2, 3, 4])
        kc2_cm = round(kc1_cm / ti_so_thu, 2)
        
        kc_thuc_cm = int(round(kc1_cm * tl1))
        kc_thuc_km = kc_thuc_cm / 100000.0
        tl2 = tl1 * ti_so_thu
        
        def fmt_dec(val):
            s = str(val)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
        str_kc1 = fmt_dec(kc1_cm)
        str_kc2 = fmt_dec(kc2_cm)
        str_km = fmt_dec(kc_thuc_km)

        noidungcauhoi = ('''Trên một bản đồ quy hoạch đô thị có tỉ lệ $1 : %s$, khoảng cách giữa cổng trường THCS và thư viện thành phố đo được là $%s\\text{ cm}$. Trên một bản đồ du lịch khác, khoảng cách thực tế giữa hai địa điểm này lại được biểu diễn bằng một đoạn thẳng dài $%s\\text{ cm}$. Hãy tính khoảng cách thực tế (theo đơn vị $\\text{km}$) và tìm tỉ lệ của bản đồ du lịch đó.'''
                         % (tl1, str_kc1, str_kc2))

        loigiai = ('''Gọi khoảng cách thực tế giữa cổng trường THCS và thư viện thành phố là $x$ ($\\text{cm}$, $x > 0$).\\*
Theo định nghĩa tỉ lệ bản đồ, ta lập được tỉ lệ thức trên bản đồ quy hoạch đô thị:\\*
$$\\frac{%s}{x} = \\frac{1}{%s}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta tính được khoảng cách thực tế là:\\*
$x = %s \\cdot %s = %s\\text{ (cm)} = %s\\text{ (km)}$.\\*
Gọi tỉ lệ của bản đồ du lịch là $1 : y$ ($y > 0$). Khi đó ta có tỉ lệ thức:\\*
$$\\frac{%s}{%s} = \\frac{1}{y}$$\\*
Suy ra: $y = \\frac{%s \\cdot 1}{%s} = %s$.\\*
Bảng tổng hợp thông số hai loại bản đồ:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Loại bản đồ} & \\textbf{Khoảng cách bản đồ} & \\textbf{Khoảng cách thực tế} & \\textbf{Tỉ lệ bản đồ} \\\\
\\hline
Bản đồ quy hoạch & $%s\\text{ cm}$ & $%s\\text{ km}$ & $1 : %s$ \\\\
\\hline
Bản đồ du lịch & $%s\\text{ cm}$ & $%s\\text{ km}$ & $1 : %s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Vậy khoảng cách thực tế giữa hai địa điểm là $%s\\text{ km}$ và tỉ lệ của bản đồ du lịch là $1 : %s$.'''
                   % (str_kc1, tl1,
                      str_kc1, tl1, kc_thuc_cm, str_km,
                      str_kc2, kc_thuc_cm,
                      kc_thuc_cm, str_kc2, tl2,
                      str_kc1, str_km, tl1,
                      str_kc2, str_km, tl2,
                      str_km, tl2))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
