# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang19_p4_b3_c7_ds6(self):
    # Dạng 19 (Thực tế + TikZ): Uốn khung thép chia ô bằng nhau và chia cuộn dây thép làm tròn độ dài
    a = Decimal('%d.%d' % (randint(1, 2), random.choice([2, 4, 6, 8])))
    b = Decimal('%d.%d' % (randint(0, 1), random.choice([5, 6, 8, 9])))
    if b < Decimal('0.5'):
        b = Decimal('0.8')
    # Frame has outer rect (a x b) plus 2 vertical dividers (length b each) + 1 horizontal divider (length a) -> 6 sub-rectangles!
    # Total wire = 2*(a + b) + 2*b + a = 3*a + 4*b
    wire_1 = 3 * a + 4 * b
    roll = Decimal('%d.%d' % (randint(35, 55), randint(1, 9)))
    num_frames = int(roll // wire_1)
    rem_wire = roll - Decimal(num_frames) * wire_1
    k_parts = random.choice([6, 7, 9])
    seg_roll = roll / Decimal(k_parts)
    r_seg_2 = _round_dec(seg_roll, '0.01')

    sa, sb, sroll = _fmt_dec_fixed(a, 1), _fmt_dec_fixed(b, 1), _fmt_dec_fixed(roll, 1)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.5,2.2);\n'
        '\\draw[line width=1pt] (1.5,0) -- (1.5,2.2);\n'
        '\\draw[line width=1pt] (3.0,0) -- (3.0,2.2);\n'
        '\\draw[line width=1pt] (0,1.1) -- (4.5,1.1);\n'
        '\\node[below=3pt] at (2.25,0) {$%s\\text{ m}$};\n'
        '\\node[left=3pt] at (0,1.1) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sa, sb)

    noidungcauhoi = (
        'Một xưởng cơ khí uốn một khung dây thép dạng hình chữ nhật dài $%s\\text{ m}$, rộng $%s\\text{ m}$, bên trong có thêm hai thanh dọc và một thanh ngang chia thành $6$ ô bằng nhau như hình vẽ:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng chiều dài dây thép cần dùng để làm một khung như trên.\n'
        '\\item Với một cuộn dây thép dài $%s\\text{ m}$, người ta uốn được nhiều nhất bao nhiêu khung như thế và còn thừa bao nhiêu mét? Nếu chia đều cuộn dây $%s\\text{ m}$ đó thành $%d$ đoạn bằng nhau thì mỗi đoạn dài bao nhiêu mét (làm tròn đến hàng phần trăm)?\n'
        '\\end{enumEX}'
    ) % (sa, sb, tikz, sroll, sroll, k_parts)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khung thép gồm $3$ thanh ngang dài $%s\\text{ m}$ và $4$ thanh dọc dài $%s\\text{ m}$.\\\\\n'
        'Tổng chiều dài dây thép làm một khung là: $3 \\cdot %s + 4 \\cdot %s = %s + %s = %s\\text{ (m)}$.\n'
        '\\item Ta có $%s : %s = %s\\ldots$, nên cuộn dây uốn được nhiều nhất $%d$ khung và còn thừa:\\\\\n'
        '$%s - %d \\cdot %s = %s - %s = %s\\text{ (m)}$.\\\\\n'
        'Nếu chia đều cuộn dây $%s\\text{ m}$ thành $%d$ đoạn thì mỗi đoạn dài $%s : %d = %s\\ldots \\approx %s\\text{ (m)}$ (làm tròn đến hàng phần trăm).\n'
        '\\end{enumEX}'
    ) % (
        sa, sb, sa, sb, _fmt_dec_exact(3 * a), _fmt_dec_exact(4 * b), _fmt_dec_exact(wire_1),
        sroll, _fmt_dec_exact(wire_1), _fmt_dec_fixed(roll / wire_1, 2), num_frames,
        sroll, num_frames, _fmt_dec_exact(wire_1), sroll, _fmt_dec_exact(Decimal(num_frames) * wire_1), _fmt_dec_exact(rem_wire),
        sroll, k_parts, sroll, k_parts, _fmt_dec_fixed(seg_roll, 4), _fmt_dec_fixed(r_seg_2, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
