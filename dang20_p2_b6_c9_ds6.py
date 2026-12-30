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
def bt_dang20_p2_b6_c9_ds6(self):
    while True:
        na = random.choice([80, 100, 120])
        nb = random.choice([80, 100])
        ka = random.randint(int(0.75 * na), na - 5)
        kb = random.randint(int(0.65 * nb), nb - 5)
        pa = Decimal(ka * 100) / Decimal(na)
        pb = Decimal(kb * 100) / Decimal(nb)
        sa = format(pa.normalize(), 'f')
        sb = format(pb.normalize(), 'f')
        if pa != pb and ('.' not in sa or len(sa.split('.')[1]) <= 1) and ('.' not in sb or len(sb.split('.')[1]) <= 1):
            fp = Fraction(ka + kb, na + nb)
            break
    pa_s = _fmt_dec(pa)
    pb_s = _fmt_dec(pb)
    fail_b_s = _fmt_dec(Decimal(100) - pb)
    better = 'Lô $A$' if pa > pb else 'Lô $B$'
    worse = 'Lô $B$' if pa > pb else 'Lô $A$'
    s_fp = '\\dfrac{%d}{%d}' % (fp.numerator, fp.denominator)
    noidungcauhoi = (
        'Một trang trại thử nghiệm gieo $%d$ hạt giống ở Lô $A$ thì thấy có $%d$ hạt nảy mầm; '
        'gieo $%d$ hạt giống ở Lô $B$ thì thấy có $%d$ hạt nảy mầm. Xét tính đúng sai của các khẳng định sau:'
    ) % (na, ka, nb, kb)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Hạt giống nảy mầm” ở Lô $A$ là $%s\\%%$' % pa_s,
             'Đúng. $\\dfrac{%d}{%d} = %s\\%%$.' % (ka, na, pa_s)),
            ('Xác suất thực nghiệm của sự kiện “Hạt giống nảy mầm” ở Lô $A$ là $%s\\%%$' % _fmt_dec(Decimal(100) - pa),
             'Sai. Đó là tỉ lệ hạt không nảy mầm; hạt nảy mầm là $%s\\%%$.' % pa_s),
        ],
        [
            ('\\True Ở Lô $B$, xác suất thực nghiệm của sự kiện “Hạt không nảy mầm” là $%s\\%%$' % fail_b_s,
             'Đúng. Số hạt không nảy mầm ở Lô $B$ là $%d - %d = %d$, chiếm $\\dfrac{%d}{%d} = %s\\%%$.' % (nb, kb, nb - kb, nb - kb, nb, fail_b_s)),
            ('Ở Lô $B$, xác suất thực nghiệm của sự kiện “Hạt không nảy mầm” là $%s\\%%$' % pb_s,
             'Sai. $%s\\%%$ là tỉ lệ nảy mầm; không nảy mầm là $%s\\%%$.' % (pb_s, fail_b_s)),
        ],
        [
            ('\\True Theo kết quả thử nghiệm, %s có xác suất thực nghiệm nảy mầm cao hơn %s' % (better, worse),
             'Đúng. So sánh $%s\\%%$ (Lô $A$) và $%s\\%%$ (Lô $B$) thấy %s cao hơn.' % (pa_s, pb_s, better)),
            ('Theo kết quả thử nghiệm, %s có xác suất thực nghiệm nảy mầm cao hơn %s' % (worse, better),
             'Sai. Thực tế %s đạt tỉ lệ nảy mầm cao hơn.' % better),
        ],
        [
            ('\\True Tính chung cả hai lô ($%d$ hạt), xác suất thực nghiệm nảy mầm là $%s$' % (na + nb, s_fp),
             'Đúng. Tổng cộng $%d + %d = %d$ hạt nảy mầm trên $%d$ hạt, tỉ số là $%s$.' % (ka, kb, ka + kb, na + nb, s_fp)),
            ('Không thể xác định xác suất thực nghiệm chung cho cả hai lô vì số hạt gieo khác nhau',
             'Sai. Ta chỉ cần chia tổng số hạt nảy mầm cho tổng số hạt đã gieo: $%s$.' % s_fp),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
