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
def bt_dang3_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pC, pB = pts
    vA = random.choice([2, 3, 4])
    ac = random.choice([4, 5, 6])
    cb = random.choice([7, 8, 9])
    vC = vA + ac
    vB = vC + cb
    ab = ac + cb
    noidungcauhoi = ('Đặt một thước thẳng chia vạch xăng-ti-mét dọc theo đoạn thẳng $%s%s$ (điểm $%s$ nằm giữa $%s$ và $%s$) sao cho các điểm $%s, %s, %s$ lần lượt trùng với các vạch $%d\\text{ cm}$, $%d\\text{ cm}$ và $%d\\text{ cm}$ trên thước.' % (pA, pB, pC, pA, pB, pA, pC, pB, vA, vC, vB))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, ab),
         'Đúng. Vì $%s$ trùng vạch $%d\\text{ cm}$ và $%s$ trùng vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, vA, pB, vB, pA, pB, vB, vA, ab)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, vB),
         'Sai. Điểm $%s$ không đặt ở vạch $0$ mà đặt ở vạch $%d\\text{ cm}$, nên $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, vA, pA, pB, vB, vA, ab)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, ac),
         'Đúng. Ta có $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pC, vC, vA, ac)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, vC),
         'Sai. Phải lấy số chỉ tại $%s$ trừ số chỉ tại $%s$: $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pC, pA, pA, pC, vC, vA, ac)),
    )
    pair3 = (
        ('\\True Đoạn thẳng $%s%s$ ngắn hơn đoạn thẳng $%s%s$ là $%d\\text{ cm}$' % (pA, pC, pC, pB, cb - ac),
         'Đúng. Ta có $%s%s = %d\\text{ cm}$, $%s%s = %d - %d = %d\\text{ (cm)}$, suy ra $%s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pC, ac, pC, pB, vB, vC, cb, pC, pB, pA, pC, cb, ac, cb - ac)),
        ('Đoạn thẳng $%s%s$ dài hơn đoạn thẳng $%s%s$' % (pA, pC, pC, pB),
         'Sai. Vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = %s%s$ nên $%s%s$ ngắn hơn $%s%s$.' % (pA, pC, ac, cb, pC, pB, pA, pC, pC, pB)),
    )
    pair4 = (
        ('\\True Nếu giữ nguyên điểm $%s$ và dời thước sao cho điểm $%s$ trùng vạch $0\\text{ cm}$ thì điểm $%s$ trùng vạch $%d\\text{ cm}$' % (pA, pA, pB, ab),
         'Đúng. Vì độ dài đoạn thẳng $%s%s$ không đổi và bằng $%d\\text{ cm}$ nên khi $%s$ ở vạch $0\\text{ cm}$ thì $%s$ ở vạch $%d\\text{ cm}$.' % (pA, pB, ab, pA, pB, ab)),
        ('Độ dài hai đoạn thẳng $%s%s$ và $%s%s$ có hiệu bằng $0$' % (pA, pC, pC, pB),
         'Sai. Vì $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$ khác nhau nên hiệu độ dài của chúng khác $0$.' % (pA, pC, ac, pC, pB, cb)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
