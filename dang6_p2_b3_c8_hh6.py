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
def bt_dang6_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pM, pB = pts
    am_10 = random.choice([25, 32, 35, 42])
    mb_10 = random.choice([45, 55, 65, 78])
    ab_10 = am_10 + mb_10
    am_dec = Decimal(str(am_10)) / Decimal('10')
    mb_dec = Decimal(str(mb_10)) / Decimal('10')
    ab_dec = Decimal(str(ab_10)) / Decimal('10')
    mb_mm = mb_10 * 10
    noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Biết $%s%s = %s\\text{ cm}$ và $%s%s = %d\\text{ mm}$.' % (pM, pA, pB, pA, pM, _fmt_dec(am_dec), pM, pB, mb_mm))
    pair1 = (
        ('\\True $%s%s + %s%s = %s%s$' % (pA, pM, pM, pB, pA, pB),
         'Đúng. Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên $%s%s + %s%s = %s%s$.' % (pM, pA, pB, pA, pM, pM, pB, pA, pB)),
        ('$%s%s + %s%s = %s%s$' % (pA, pM, pA, pB, pM, pB),
         'Sai. Do $%s$ nằm giữa $%s$ và $%s$ nên độ dài đoạn lớn $%s%s$ phải bằng tổng $%s%s + %s%s$.' % (pM, pA, pB, pA, pB, pA, pM, pM, pB)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pB, _fmt_dec(ab_dec)),
         'Đúng. Đổi $%s%s = %d\\text{ mm} = %s\\text{ cm}$, suy ra $%s%s = %s + %s = %s\\text{ (cm)}$.' % (pM, pB, mb_mm, _fmt_dec(mb_dec), pA, pB, _fmt_dec(am_dec), _fmt_dec(mb_dec), _fmt_dec(ab_dec))),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pB, _fmt_dec(Decimal(str(am_10 + mb_mm)) / Decimal('10'))),
         'Sai. Chưa đổi $%d\\text{ mm}$ ra đơn vị $\\text{cm}$ trước khi cộng; đúng phải là $%s + %s = %s\\text{ (cm)}$.' % (mb_mm, _fmt_dec(am_dec), _fmt_dec(mb_dec), _fmt_dec(ab_dec))),
    )
    pair3 = (
        ('\\True $%s%s < %s%s$' % (pA, pM, pM, pB),
         'Đúng. Vì $%s%s = %s\\text{ cm} < %s\\text{ cm} = %s%s$ nên $%s%s < %s%s$.' % (pA, pM, _fmt_dec(am_dec), _fmt_dec(mb_dec), pM, pB, pA, pM, pM, pB)),
        ('$%s%s > %s%s$' % (pA, pM, pM, pB),
         'Sai. Vì $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ nên $%s%s < %s%s$.' % (pA, pM, _fmt_dec(am_dec), pM, pB, _fmt_dec(mb_dec), pA, pM, pM, pB)),
    )
    pair4 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ hơn độ dài đoạn thẳng $%s%s$ là $%s\\text{ cm}$' % (pM, pB, pA, pM, _fmt_dec(mb_dec - am_dec)),
         'Đúng. Ta có $%s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pM, pB, pA, pM, _fmt_dec(mb_dec), _fmt_dec(am_dec), _fmt_dec(mb_dec - am_dec))),
        ('Điểm $%s$ nằm ngoài đoạn thẳng $%s%s$' % (pM, pA, pB),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ thuộc đoạn thẳng $%s%s$.' % (pM, pA, pB, pM, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
