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
def bt_dang15_p2_b3_c8_hh6(self):
    k = random.choice([3, 4, 5])
    m = random.choice([2, 3, 4])
    total_pts = k + m
    total_seg = int(sp.binomial(total_pts, 2))
    seg_on_d = int(sp.binomial(k, 2))
    seg_cross = k * m
    total_lines = 1 + seg_cross + int(sp.binomial(m, 2))
    noidungcauhoi = ('Cho đường thẳng $d$. Lấy $%d$ điểm phân biệt nằm trên đường thẳng $d$ và $%d$ điểm phân biệt nằm ngoài đường thẳng $d$ sao cho ngoài $%d$ điểm trên $d$ thì không có ba điểm nào khác thẳng hàng.' % (k, m, k))
    pair1 = (
        ('\\True Có tất cả $%d$ đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho' % (total_seg, total_pts),
         'Đúng. Số đoạn thẳng tạo bởi hai điểm phân biệt bất kì trong $%d$ điểm (bất kể có thẳng hàng hay không) là $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).' % (total_pts, total_pts, total_pts - 1, total_seg)),
        ('Chỉ có tất cả $%d$ đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho' % (total_lines, total_pts),
         'Sai. $%d$ là số đường thẳng phân biệt đi qua ít nhất hai điểm; còn số đoạn thẳng phân biệt là $\\dfrac{%d \\cdot %d}{2} = %d$ (vì các điểm trên $d$ vẫn tạo ra $%d$ đoạn thẳng khác nhau).' % (total_lines, total_pts, total_pts - 1, total_seg, seg_on_d)),
    )
    pair2 = (
        ('\\True Có đúng $%d$ đoạn thẳng mà cả hai đầu mút đều nằm trên đường thẳng $d$' % seg_on_d,
         'Đúng. Chọn hai đầu mút trong $%d$ điểm nằm trên $d$ tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).' % (k, k, k - 1, seg_on_d)),
        ('Vì $%d$ điểm trên $d$ thẳng hàng nên chúng chỉ tạo ra $1$ đoạn thẳng nằm trên $d$' % k,
         'Sai. Hai đoạn thẳng có cặp đầu mút khác nhau thì luôn là hai đoạn thẳng khác nhau, nên $%d$ điểm trên $d$ tạo ra $\\dfrac{%d \\cdot %d}{2} = %d$ đoạn thẳng.' % (k, k, k - 1, seg_on_d)),
    )
    pair3 = (
        ('\\True Có tất cả $%d$ đoạn thẳng nối một điểm nằm trên $d$ với một điểm nằm ngoài $d$' % seg_cross,
         'Đúng. Mỗi điểm trên $d$ ($%d$ điểm) nối với một điểm ngoài $d$ ($%d$ điểm) tạo thành $%d \\cdot %d = %d$ (đoạn thẳng).' % (k, m, k, m, seg_cross)),
        ('Số đoạn thẳng tạo thành bằng với số đường thẳng phân biệt đi qua ít nhất hai điểm trong $%d$ điểm đã cho' % total_pts,
         'Sai. Do có $%d$ điểm thẳng hàng trên $d$ cùng nằm trên $1$ đường thẳng (nhưng tạo thành $%d > 1$ đoạn thẳng) nên số đoạn thẳng nhiều hơn số đường thẳng.' % (k, seg_on_d)),
    )
    pair4 = (
        ('\\True Hiệu giữa tổng số đoạn thẳng và tổng số đường thẳng phân biệt đi qua ít nhất hai điểm trên hình là $%d$' % (total_seg - total_lines),
         'Đúng. Tổng số đường thẳng phân biệt là $1 + %d + \\dfrac{%d \\cdot %d}{2} = %d$; suy ra số đoạn thẳng nhiều hơn số đường thẳng là $%d - %d = %d$.' % (seg_cross, m, m - 1, total_lines, total_seg, total_lines, total_seg - total_lines)),
        ('Mọi đoạn thẳng có một đầu mút trên $d$ và một đầu mút ngoài $d$ đều đi qua ít nhất $3$ điểm đã cho' % (),
         'Sai. Vì ngoài $%d$ điểm trên $d$ không có ba điểm nào khác thẳng hàng nên mỗi đoạn thẳng nối điểm trên $d$ với điểm ngoài $d$ chỉ đi qua đúng $2$ điểm đã cho.' % k),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
