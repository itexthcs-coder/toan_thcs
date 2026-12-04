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

def bt_dang20_p4_b2_c1_ds7(self):
    # Dạng 20: Bài toán Năng suất công việc – Làm chung, làm riêng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        t1_dec, t2_int, run1_dec, run2_dec = random.choice([
            ('4.5', 6, '1.5', '2.4'),
            ('7.5', 5, '2.5', '1.5'),
            ('4.5', 9, '1.5', '3.6')
        ])
        t1 = frac(Decimal(t1_dec))
        t2 = frac(t2_int, 1)
        run1 = frac(Decimal(run1_dec))
        run2 = frac(Decimal(run2_dec))
        
        rate1 = frac(1, 1) / t1
        rate2 = frac(1, 1) / t2
        
        part1 = rate1 * run1
        part2 = rate2 * run2
        total_filled = part1 + part2
        remain = frac(1, 1) - total_filled
        
        s_t1 = fmt_dec(t1_dec)
        s_run1 = fmt_dec(run1_dec)
        s_run2 = fmt_dec(run2_dec)
        f_rate1 = fmt_frac(rate1)
        f_rate2 = fmt_frac(rate2)
        f_run1 = fmt_frac(run1)
        f_run2 = fmt_frac(run2)
        f_part1 = fmt_frac(part1)
        f_part2 = fmt_frac(part2)
        f_tot = fmt_frac(total_filled)
        f_rem = fmt_frac(remain)
        
        noidungcauhoi = (
            "Hai vòi nước cùng chảy vào một bể cạn với thời gian chảy riêng đầy bể và thời gian mở từng vòi được cho trong bảng sau:\\*\n"
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|c|}\n"
            "\\hline\n"
            "\\textbf{Vòi nước} & \\textbf{Thời gian chảy riêng đầy bể} & \\textbf{Thời gian mở vòi thực tế} \\\\ \\hline\n"
            "Vòi thứ nhất & $%s\\text{ giờ}$ & $%s\\text{ giờ}$ \\\\ \\hline\n"
            "Vòi thứ hai & $%d\\text{ giờ}$ & $%s\\text{ giờ}$ \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}\\*\n"
            "Người ta mở vòi thứ nhất chảy một mình hết thời gian quy định rồi khóa lại, sau đó mở tiếp vòi thứ hai chảy một mình hết thời gian quy định rồi khóa lại. Hỏi còn lại bao nhiêu phần của bể chưa có nước?"
            % (s_t1, s_run1, t2_int, s_run2)
        )
        
        line1 = "- Trong $1\\text{ giờ}$, vòi thứ nhất chảy một mình được: $1 : %s = %s$ (bể).\\*\n" % (s_t1, f_rate1)
        line2 = "- Trong $1\\text{ giờ}$, vòi thứ hai chảy một mình được: $1 : %d = %s$ (bể).\\*\n" % (t2_int, f_rate2)
        line3 = "- Lượng nước vòi thứ nhất chảy được trong $%s\\text{ giờ}$ là: $%s \\cdot %s = %s \\cdot %s = %s$ (bể).\\*\n" % (s_run1, f_rate1, s_run1, f_rate1, f_run1, f_part1)
        line4 = "- Lượng nước vòi thứ hai chảy được trong $%s\\text{ giờ}$ là: $%s \\cdot %s = %s \\cdot %s = %s$ (bể).\\*\n" % (s_run2, f_rate2, s_run2, f_rate2, f_run2, f_part2)
        line5 = "- Phần bể còn lại chưa có nước là: $1 - \\left(%s + %s\\right) = 1 - %s = %s$ (bể)." % (f_part1, f_part2, f_tot, f_rem)
        loigiai = line1 + line2 + line3 + line4 + line5

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang20_p4_b2_c1_ds7(None))
