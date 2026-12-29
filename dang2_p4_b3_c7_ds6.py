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

def bt_dang2_p4_b3_c7_ds6(self):
    # Dạng 2: Phát hiện, giải thích và sửa lỗi sai thường gặp khi làm tròn số
    ip1 = randint(12, 48)
    d1_c = randint(5, 9)
    n1 = Decimal('%d.04%d' % (ip1, d1_c))  # làm tròn hàng phần mười được ip1.0, bạn viết thành ip1 (bỏ số 0) hoặc ip1.1

    ip2 = randint(15, 45)
    d2_1 = randint(2, 6)
    d2_2 = randint(6, 9)
    n2 = -Decimal('%d.%d%d' % (ip2, d2_1, d2_2))
    r2_ok = _round_dec(n2, '0.1')
    r2_bad = -(Decimal('%d.%d' % (ip2, d2_1)))  # sai do bạn nghĩ tăng tức là đi về phía 0

    ip3 = randint(6, 25)
    n3 = Decimal('%d.4%d3' % (ip3, randint(6, 9)))  # làm tròn tuần tự thành ip3+1 thay vì ip3
    r3_ok = _round_dec(n3, '1')
    r3_bad = Decimal(ip3 + 1)

    noidungcauhoi = (
        'Khi làm bài tập về làm tròn số, bạn Hùng làm như sau:\\\\\n'
        '(1) Làm tròn số $%s$ đến hàng phần mười được kết quả là $%s$;\\\\\n'
        '(2) Làm tròn số $%s$ đến hàng phần mười được kết quả là $%s$;\\\\\n'
        '(3) Làm tròn số $%s$ đến hàng đơn vị qua hai bước (làm tròn đến hàng phần mười được $%s,5$ rồi làm tròn tiếp đến hàng đơn vị) được $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra điểm chưa chính xác trong từng câu làm bài của bạn Hùng.\n'
        '\\item Trình bày lại kết quả đúng cho cả ba câu trên.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(n1, 3), _fmt_dec_fixed(Decimal(ip1), 0),
        _fmt_dec_fixed(n2, 2), _fmt_dec_fixed(r2_bad, 1),
        _fmt_dec_fixed(n3, 3), ip3, _fmt_dec_fixed(r3_bad, 0)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra lỗi sai:\\\\\n'
        '- Câu (1): Khi làm tròn đến hàng phần mười mà chữ số hàng phần mười bằng $0$, ta phải giữ nguyên chữ số $0$ ở hàng phần mười để phân biệt với kết quả làm tròn đến hàng đơn vị.\\\\\n'
        '- Câu (2): Để làm tròn số thập phân âm, ta phải làm tròn số đối của nó ($%s$) đến hàng phần mười (có chữ số hàng phần trăm là $%d \\ge 5$) rồi mới đặt dấu "$-$" trước kết quả; bạn Hùng đã giữ nguyên chữ số $%d$ nên sai.\\\\\n'
        '- Câu (3): Muốn làm tròn một số đến hàng nào thì phải làm tròn trực tiếp từ số ban đầu, không được làm tròn gián tiếp qua các hàng trung gian.\n'
        '\\item Kết quả đúng:\\\\\n'
        '- Câu (1): Làm tròn $%s$ đến hàng phần mười được $%s$.\\\\\n'
        '- Câu (2): Số đối của $%s$ là $%s \\approx %s$, nên làm tròn $%s$ đến hàng phần mười được $%s$.\\\\\n'
        '- Câu (3): Số $%s$ có chữ số hàng phần mười là $4 < 5$ nên làm tròn trực tiếp đến hàng đơn vị được $%s$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(-n2, 2), d2_2, d2_1,
        _fmt_dec_fixed(n1, 3), _fmt_dec_fixed(_round_dec(n1, '0.1'), 1),
        _fmt_dec_fixed(n2, 2), _fmt_dec_fixed(-n2, 2), _fmt_dec_fixed(-r2_ok, 1), _fmt_dec_fixed(n2, 2), _fmt_dec_fixed(r2_ok, 1),
        _fmt_dec_fixed(n3, 3), _fmt_dec_fixed(r3_ok, 0)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
