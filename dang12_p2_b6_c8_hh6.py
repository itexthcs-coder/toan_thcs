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


def bt_dang12_p2_b6_c8_hh6(self):
    low = random.choice([85, 86, 87])
    high = random.choice([93, 94, 95])
    noidungcauhoi = ('Cho góc $\\widehat{M} = n^\\circ$ với $n$ là số tự nhiên thỏa mãn $%d \\le n \\le %d$.' % (low, high))
    acutes = [k for k in range(low, 90)]
    obtuses = [k for k in range(91, high + 1)]
    tot = high - low + 1
    p1 = (
        ('\\True Có đúng $%d$ giá trị của $n$ để $\\widehat{M}$ là góc nhọn' % len(acutes),
         'Đúng. Để $\\widehat{M}$ là góc nhọn thì $0 < n < 90$, gồm các giá trị $%s$ (có $%d$ giá trị).' % (', '.join(str(x) for x in acutes), len(acutes))),
        ('Có đúng $%d$ giá trị của $n$ để $\\widehat{M}$ là góc nhọn' % (len(acutes) + 1),
         'Sai. $n = 90$ cho góc vuông (không phải góc nhọn), nên chỉ có $%d$ giá trị của $n$ cho góc nhọn.' % len(acutes)),
    )
    p2 = (
        ('\\True Có đúng $%d$ giá trị của $n$ để $\\widehat{M}$ là góc tù' % len(obtuses),
         'Đúng. Để $\\widehat{M}$ là góc tù thì $90 < n < 180$, gồm các giá trị $%s$ (có $%d$ giá trị).' % (', '.join(str(x) for x in obtuses), len(obtuses))),
        ('Có đúng $%d$ giá trị của $n$ để $\\widehat{M}$ là góc tù' % (len(obtuses) + 1),
         'Sai. $n = 90$ cho góc vuông, nên chỉ có $%d$ giá trị của $n$ tạo ra góc tù.' % len(obtuses)),
    )
    p3 = (
        ('\\True Có duy nhất $1$ giá trị $n = 90$ để $\\widehat{M}$ là góc vuông' % (),
         'Đúng. Vì $%d \\le 90 \\le %d$ nên $n = 90$ cho góc vuông duy nhất.' % (low, high)),
        ('Không có giá trị nào của $n$ để $\\widehat{M}$ là góc vuông' % (),
         'Sai. Giá trị $n = 90$ nằm trong khoảng đã cho và cho $\\widehat{M} = 90^\\circ$ là góc vuông.'),
    )
    p4 = (
        ('\\True Trong tất cả $%d$ giá trị đã cho của $n$, không có giá trị nào tạo thành góc bẹt' % tot,
         'Đúng. Góc bẹt có số đo $180^\\circ$, mà $n \\le %d < 180$ nên không thể có góc bẹt.' % high),
        ('Giá trị lớn nhất của $n$ trong khoảng đã cho tạo thành góc bẹt' % (),
         'Sai. Với $n = %d$, ta có $90^\\circ < %d^\\circ < 180^\\circ$ nên là góc tù, không phải góc bẹt.' % (high, high)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
