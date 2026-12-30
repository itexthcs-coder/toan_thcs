import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang17_p2_b2_c9_ds6(self):
    # Huy chuong: Dong [15; 24), Bac [24; 31), Vang >= 31
    c_dong = random.sample(range(16, 24), random.randint(2, 3))
    c_bac = random.sample(range(24, 31), random.randint(2, 4))
    c_vang = random.sample(range(31, 40), random.randint(2, 4))
    scores = c_dong + c_bac + c_vang
    random.shuffle(scores)
    n_tot = len(scores)
    n_v, n_b, n_d = len(c_vang), len(c_bac), len(c_dong)
    sc_txt = '; '.join('$%d$' % s for s in scores)
    noidungcauhoi = (
        'Trong một kì thi học sinh giỏi, $%d$ thí sinh của một đội tuyển đạt số điểm lần lượt như sau:\\\\\n%s.\\\\\n'
        'Quy chế trao huy chương theo điểm số như sau: từ $15$ đến dưới $24$ điểm đạt Huy chương đồng; từ $24$ đến dưới $31$ điểm đạt Huy chương bạc; từ $31$ điểm trở lên đạt Huy chương vàng. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (n_tot, sc_txt)
    p1 = (
        ('\\True Đội tuyển giành được đúng $%d$ Huy chương vàng' % n_v,
         'Đúng. Các mức điểm từ $31$ trở lên là $%s$, gồm $%d$ thí sinh đạt Huy chương vàng.' % (', '.join(str(x) for x in sorted(c_vang)), n_v)),
        ('Đội tuyển giành được đúng $%d$ Huy chương vàng' % (n_v + 1),
         'Sai. Chỉ có $%d$ thí sinh đạt từ $31$ điểm trở lên.' % n_v),
    )
    if n_b <= n_v + n_d:
        p2_false = ('Số thí sinh đạt Huy chương bạc nhiều hơn tổng số thí sinh đạt vàng và đồng',
                    'Sai. Số Huy chương bạc là $%d$, không vượt quá tổng Vàng và Đồng ($%d$).' % (n_b, n_v + n_d))
    else:
        p2_false = ('Số thí sinh đạt Huy chương đồng là $%d$' % (n_d + 2),
                    'Sai. Số thí sinh đạt Huy chương đồng là $%d$.' % n_d)
    p2 = (
        ('\\True Số thí sinh đạt Huy chương bạc là $%d$ và Huy chương đồng là $%d$' % (n_b, n_d),
         'Đúng. Mức $24$ đến dưới $31$ điểm có $%d$ bạn (Bạc); mức $15$ đến dưới $24$ điểm có $%d$ bạn (Đồng).' % (n_b, n_d)),
        p2_false,
    )
    p3 = (
        ('\\True Có tất cả $%d$ thí sinh đạt từ $24$ điểm trở lên (tức đạt từ Huy chương bạc trở lên)' % (n_v + n_b),
         'Đúng. Số thí sinh đạt từ $24$ điểm trở lên là $%d + %d = %d$.' % (n_v, n_b, n_v + n_b)),
        ('Có tất cả $%d$ thí sinh đạt từ $24$ điểm trở lên' % (n_v + n_b - 1),
         'Sai. Số lượng đúng là $%d + %d = %d$.' % (n_v, n_b, n_v + n_b)),
    )
    pct_v = _fmt_dec((Decimal(n_v * 100) / Decimal(n_tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    p4 = (
        ('\\True Tỉ lệ phần trăm thí sinh đạt Huy chương vàng trong đội tuyển (làm tròn đến chữ số thập phân thứ nhất) là $%s\\%%$' % pct_v,
         'Đúng. Tỉ lệ đạt Huy chương vàng là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (n_v, n_tot, pct_v)),
        ('Tổng số học sinh trong bảng thống kê huy chương khác với số thí sinh ban đầu là $%d$' % n_tot,
         'Sai. Tổng số huy chương $%d + %d + %d = %d$ khớp hoàn toàn với số thí sinh dự thi.' % (n_v, n_b, n_d, n_tot)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
