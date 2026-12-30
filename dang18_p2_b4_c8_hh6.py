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


def bt_dang18_p2_b4_c8_hh6(self):
    # Real-world 3: O to chay tren quang duong AB (HD3 + H.8.37 SGK tr.55)
    v = random.choice([40, 50, 60])
    t_total = random.choice([2, 4])
    S = v * t_total
    half_S = S // 2
    t_half = t_total // 2
    t_extra_10 = 15 if t_total == 2 else 25
    t_extra = Decimal(str(t_extra_10)) / Decimal('10')
    s_extra = Decimal(str(v)) * t_extra
    dist_to_M = s_extra - Decimal(str(half_S))
    s_t_extra = _fmt_dec(t_extra)
    s_s_extra = _fmt_dec(s_extra)
    s_dist_M = _fmt_dec(dist_to_M)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[left] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[right] {$B$};\n'
        '\\node[below] at (3,-0.15) {$%d\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % S
    noidungcauhoi = ('Một chiếc xe ô tô chạy với vận tốc không đổi trên quãng đường thẳng $AB$ dài $%d\\text{ km}$ từ vị trí $A$ đến vị trí $B$ hết $%d$ giờ (hình vẽ). Gọi $M$ là điểm chính giữa (trung điểm) của quãng đường $AB$.\\\n%s' % (S, t_total, tikz))
    pair1 = (
        ('\\True Sau khi đi được $%d$ giờ, xe ở đúng vị trí điểm $M$ và cách $A$ một khoảng bằng $%d\\text{ km}$' % (t_half, half_S),
         'Đúng. Vận tốc của xe là $\\dfrac{%d}{%d} = %d\\text{ km/h}$. Sau $%d$ giờ xe đi được $%d \\cdot %d = %d\\text{ km} = \\dfrac{AB}{2}$, tức đến đúng trung điểm $M$.' % (S, t_total, v, t_half, v, t_half, half_S)),
        ('Vận tốc của chiếc xe ô tô là $%d\\text{ km/h}$' % (v + 10),
         'Sai. Vận tốc không đổi của xe là $\\dfrac{%d}{%d} = %d\\text{ (km/h)}$.' % (S, t_total, v)),
    )
    pair2 = (
        ('\\True Khoảng cách từ vị trí của xe sau $%d$ giờ đến vị trí $B$ cũng bằng $%d\\text{ km}$' % (t_half, half_S),
         'Đúng. Vì $M$ là trung điểm của $AB$ nên $MB = MA = %d\\text{ km}$.' % half_S),
        ('Sau $%d$ giờ, xe còn cách vị trí $B$ một khoảng lớn hơn $%d\\text{ km}$' % (t_half, half_S),
         'Sai. Sau $%d$ giờ xe ở trung điểm $M$ nên cách $B$ đúng bằng $%d\\text{ km}$.' % (t_half, half_S)),
    )
    pair3 = (
        ('\\True Nếu xe chạy được $%s$ giờ từ $A$ thì khi đó xe đang nằm trên đoạn đường $MB$ và cách trung điểm $M$ một khoảng $%s\\text{ km}$' % (s_t_extra, s_dist_M),
         'Đúng. Sau $%s$ giờ xe đi được $%d \\cdot %s = %s\\text{ km}$. Vì $%d < %s < %d$ nên xe nằm giữa $M$ và $B$, cách $M$ một khoảng $%s - %d = %s\\text{ (km)}$.' % (s_t_extra, v, s_t_extra, s_s_extra, half_S, s_s_extra, S, s_s_extra, half_S, s_dist_M)),
        ('Nếu xe chạy được $%s$ giờ từ $A$ thì xe đã vượt quá điểm $B$' % s_t_extra,
         'Sai. Quãng đường đi được là $%s\\text{ km} < %d\\text{ km}$ nên xe chưa tới $B$.' % (s_s_extra, S)),
    )
    pair4 = (
        ('\\True Thời gian xe đi hết nửa quãng đường $AM$ bằng một nửa thời gian đi cả quãng đường $AB$' % (),
         'Đúng. Do xe chuyển động với vận tốc không đổi và $AM = \\dfrac{AB}{2}$ nên thời gian đi đoạn $AM$ là $\\dfrac{%d}{2} = %d$ giờ.' % (t_total, t_half)),
        ('Nếu tại trung điểm $M$ xe quay đầu trở về $A$ thì tổng quãng đường đã đi bằng $%d\\text{ km}$' % (half_S),
         'Sai. Đi từ $A$ đến $M$ rồi quay về $A$ thì tổng quãng đường bằng $AM + MA = %d + %d = %d\\text{ km}$.' % (half_S, half_S, S)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
