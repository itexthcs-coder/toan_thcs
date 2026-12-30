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


def bt_dang13_p2_b6_c8_hh6(self):
    b = random.choice([25, 30, 35, 40])
    d = random.choice([20, 30, 40, 50, 60])
    a = b + d
    # dam bao a < 180 va khac 90 de tranh nhieu
    while a == 90 or a >= 170:
        b = random.choice([25, 30, 35])
        d = random.choice([20, 40, 50])
        a = b + d
    S = a + b
    kind_a = 'góc nhọn' if a < 90 else 'góc tù'
    wrong_a = 'góc tù' if a < 90 else 'góc nhọn'
    noidungcauhoi = ('Cho hai góc $\\widehat{xOy}$ và $\\widehat{mAn}$ có tổng số đo bằng $%d^\\circ$ và hiệu $\\widehat{xOy} - \\widehat{mAn} = %d^\\circ$.' % (S, d))
    p1 = (
        ('\\True Số đo góc $\\widehat{xOy}$ bằng $%d^\\circ$' % a,
         'Đúng. $\\widehat{xOy} = (%d^\\circ + %d^\\circ) : 2 = %d^\\circ$.' % (S, d, a)),
        ('Số đo góc $\\widehat{xOy}$ bằng $%d^\\circ$' % b,
         'Sai. $\\widehat{xOy}$ là góc lớn hơn nên bằng $(%d^\\circ + %d^\\circ) : 2 = %d^\\circ$.' % (S, d, a)),
    )
    p2 = (
        ('\\True Số đo góc $\\widehat{mAn}$ bằng $%d^\\circ$ và đây là góc nhọn' % b,
         'Đúng. $\\widehat{mAn} = %d^\\circ - %d^\\circ = %d^\\circ < 90^\\circ$ nên là góc nhọn.' % (S, a, b)),
        ('Số đo góc $\\widehat{mAn}$ bằng $%d^\\circ$' % (b + 10),
         'Sai. $\\widehat{mAn} = (%d^\\circ - %d^\\circ) : 2 = %d^\\circ$.' % (S, d, b)),
    )
    p3 = (
        ('\\True Góc $\\widehat{xOy}$ là %s' % kind_a,
         'Đúng. Vì $\\widehat{xOy} = %d^\\circ$ nên đây là %s.' % (a, kind_a)),
        ('Góc $\\widehat{xOy}$ là %s' % wrong_a,
         'Sai. Vì $\\widehat{xOy} = %d^\\circ$ nên là %s.' % (a, kind_a)),
    )
    if S < 90:
        p4_t = ('Tổng hai góc nhỏ hơn góc vuông đúng $%d^\\circ$' % (90 - S),
                'Đúng. $90^\\circ - %d^\\circ = %d^\\circ$.' % (S, 90 - S))
        p4_f = ('Tổng hai góc lớn hơn góc vuông',
                'Sai. Tổng hai góc bằng $%d^\\circ < 90^\\circ$.' % S)
    elif S == 90:
        p4_t = ('Tổng số đo hai góc đúng bằng số đo một góc vuông',
                'Đúng. Tổng số đo hai góc bằng $90^\\circ$.')
        p4_f = ('Tổng hai góc lớn hơn góc vuông',
                'Sai. Tổng hai góc bằng đúng $90^\\circ$.')
    else:
        p4_t = ('Tổng số đo hai góc lớn hơn số đo một góc vuông đúng $%d^\\circ$' % (S - 90),
                'Đúng. Vì $%d^\\circ - 90^\\circ = %d^\\circ$.' % (S, S - 90))
        p4_f = ('Tổng hai góc nhỏ hơn góc vuông',
                'Sai. Tổng hai góc bằng $%d^\\circ > 90^\\circ$.' % S)
    p4 = (('\\True ' + p4_t[0], p4_t[1]), p4_f)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
