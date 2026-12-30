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


def bt_dang11_p2_b6_c8_hh6(self):
    g1, g2 = random.sample(['xOy', 'yOz'], 2)
    if g1 == 'yOz':
        g1, g2 = 'yOz', 'xOy'
    a = random.choice([25, 35, 45, 55, 65])
    b = 90 - a
    c = 180 - a
    noidungcauhoi = ('Cho ba góc $\\widehat{A}, \\widehat{B}, \\widehat{C}$ biết $\\widehat{A} = %d^\\circ$, $\\widehat{A} + \\widehat{B} = 90^\\circ$ và $\\widehat{A} + \\widehat{C} = 180^\\circ$.' % a)
    p1 = (
        ('\\True Số đo góc $\\widehat{B}$ bằng $%d^\\circ$' % b,
         'Đúng. $\\widehat{B} = 90^\\circ - \\widehat{A} = 90^\\circ - %d^\\circ = %d^\\circ$.' % (a, b)),
        ('Số đo góc $\\widehat{B}$ bằng $%d^\\circ$' % (b + 10),
         'Sai. $\\widehat{B} = 90^\\circ - %d^\\circ = %d^\\circ$.' % (a, b)),
    )
    p2 = (
        ('\\True Số đo góc $\\widehat{C}$ bằng $%d^\\circ$ và $\\widehat{C}$ là góc tù' % c,
         'Đúng. $\\widehat{C} = 180^\\circ - %d^\\circ = %d^\\circ$; vì $90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{C}$ là góc tù.' % (a, c, c)),
        ('Góc $\\widehat{C}$ là góc nhọn' % (),
         'Sai. $\\widehat{C} = 180^\\circ - %d^\\circ = %d^\\circ > 90^\\circ$ nên là góc tù.' % (a, c)),
    )
    p3 = (
        ('\\True Tổng số đo của hai góc $\\widehat{B}$ và $\\widehat{C}$ bằng $%d^\\circ$' % (b + c),
         'Đúng. $\\widehat{B} + \\widehat{C} = %d^\\circ + %d^\\circ = %d^\\circ$.' % (b, c, b + c)),
        ('Hiệu $\\widehat{C} - \\widehat{B}$ bằng $100^\\circ$' % (),
         'Sai. $\\widehat{C} - \\widehat{B} = %d^\\circ - %d^\\circ = 90^\\circ$ (bằng đúng $1$ góc vuông).' % (c, b)),
    )
    if a == b:
        p4_t = ('Hai góc $\\widehat{A}$ và $\\widehat{B}$ có số đo bằng nhau ($%d^\\circ$)' % a,
                'Đúng. Vì $\\widehat{A} = %d^\\circ$ và $\\widehat{B} = 90^\\circ - %d^\\circ = %d^\\circ$.' % (a, a, b))
        p4_f = ('Góc $\\widehat{A}$ lớn hơn góc $\\widehat{B}$',
                'Sai. Hai góc đều bằng $45^\\circ$ nên $\\widehat{A} = \\widehat{B}$.')
    else:
        cmp_str = '$\\widehat{A} < \\widehat{B}$' if a < b else '$\\widehat{A} > \\widehat{B}$'
        wrong_str = '$\\widehat{A} > \\widehat{B}$' if a < b else '$\\widehat{A} < \\widehat{B}$'
        p4_t = ('So sánh hai góc $\\widehat{A}$ và $\\widehat{B}$ ta có %s' % cmp_str,
                'Đúng. Vì $\\widehat{A} = %d^\\circ$ và $\\widehat{B} = %d^\\circ$.' % (a, b))
        p4_f = ('So sánh hai góc $\\widehat{A}$ và $\\widehat{B}$ ta có %s' % wrong_str,
                'Sai. Vì $\\widehat{A} = %d^\\circ$ còn $\\widehat{B} = %d^\\circ$.' % (a, b))
    p4 = (('\\True ' + p4_t[0], p4_t[1]), p4_f)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
