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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang20_p3_b4_c8_hh6(self):
    # Real-world 5: Hang rao thang AB dai L, M trung diem AB; C cach A mot khoang a, D cach B mot khoang b; N trung diem CD -> tinh MN
    L = random.choice([12, 14, 16, 18, 20])
    half_L = L // 2
    a = random.choice([1, 2, 3, 4])
    b = random.choice([1, 2, 3, 4])
    while b == a:
        b = random.choice([1, 2, 3, 4])
    cd = L - a - b
    half_cd = Decimal(str(cd)) / Decimal('2')
    cn = Decimal(str(a)) + half_cd
    mn = abs(Decimal(str(half_L)) - cn)
    kq_str = _fmt_dec(mn)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (1.0,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (D) at (4.4,0);\n'
        '\\coordinate (B) at (6.0,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (C) circle (1.2pt) node[above] {$C$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (D) circle (1.2pt) node[above] {$D$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trên một đoạn hàng rào thẳng $AB$ dài $%d\\text{ m}$ (hình vẽ), bác An đặt cột trụ chính tại trung điểm $M$ của $AB$. Từ đầu $A$ đi vào $%d\\text{ m}$ bác đặt chậu hoa $C$, còn từ đầu $B$ đi vào $%d\\text{ m}$ bác đặt ghế đá $D$.\\\n%sGọi $N$ là trung điểm của đoạn thẳng $CD$. Tính khoảng cách $MN$ (đơn vị: mét).' % (L, a, b, tikz))
    if Decimal(str(half_L)) >= cn:
        diff_expr = '%d - %s' % (half_L, _fmt_dec(cn))
    else:
        diff_expr = '%s - %d' % (_fmt_dec(cn), half_L)
    loigiai = ('Vì $M$ là trung điểm của $AB$ nên $AM = \\dfrac{%d}{2} = %d\\text{ (m)}$.\\\nĐộ dài đoạn thẳng $CD$ là: $CD = AB - AC - BD = %d - %d - %d = %d\\text{ (m)}$.\\\nVì $N$ là trung điểm của $CD$ nên $CN = \\dfrac{%d}{2} = %s\\text{ (m)}$.\\\nKhoảng cách từ đầu $A$ đến điểm $N$ là: $AN = AC + CN = %d + %s = %s\\text{ (m)}$.\\\nTrên đoạn thẳng $AB$, cả $M$ và $N$ đều tính từ đầu $A$, nên khoảng cách giữa $M$ và $N$ là: $MN = %s = %s\\text{ (m)}$.' % (L, half_L, L, a, b, cd, cd, _fmt_dec(half_cd), a, _fmt_dec(half_cd), _fmt_dec(cn), diff_expr, kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
