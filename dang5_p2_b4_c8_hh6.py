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


def bt_dang5_p2_b4_c8_hh6(self):
    pts = random.sample(['P', 'Q', 'E', 'F', 'A', 'B', 'M', 'N'], 4)
    pP, pQ, pE, pF = pts
    k = random.choice([2, 3, 4, 5])
    pf = Decimal(str(k)) / Decimal('2')
    pe = 2 * pf
    pq = 4 * pf
    fq = 3 * pf
    s_pq = _fmt_dec(pq)
    s_pe = _fmt_dec(pe)
    s_pf = _fmt_dec(pf)
    s_fq = _fmt_dec(fq)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s$ có độ dài $%s$ đơn vị. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pP, pQ, s_pq, pE, pP, pQ, pF, pP, pE))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pP, pE, s_pe),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%s}{2} = %s$ (đơn vị).' % (pE, pP, pQ, pP, pE, pP, pQ, s_pq, s_pe)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pE, pQ, s_pf),
         'Sai. $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = %s$ đơn vị.' % (pE, pP, pQ, pE, pQ, pP, pE, s_pe)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pP, pF, s_pf),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%s}{2} = %s$ (đơn vị).' % (pF, pP, pE, pP, pF, pP, pE, s_pe, s_pf)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pE, pF, s_pe),
         'Sai. $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = %s$ đơn vị.' % (pF, pP, pE, pE, pF, pP, pF, s_pf)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pF, pQ, s_fq),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s$ (đơn vị).' % (pE, pF, pQ, pF, pQ, pF, pE, pE, pQ, s_pf, s_pe, s_fq)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s$ đơn vị' % (pF, pQ, s_pe),
         'Sai. Ta có $%s%s = %s%s - %s%s = %s - %s = %s$ (đơn vị).' % (pF, pQ, pP, pQ, pP, pF, s_pq, s_pf, s_fq)),
    )
    pair4 = (
        ('\\True Đoạn thẳng $%s%s$ có độ dài bằng $\\dfrac{1}{4}$ độ dài đoạn thẳng $%s%s$' % (pE, pF, pP, pQ),
         'Đúng. Ta có $%s%s = \\dfrac{1}{2}%s%s = \\dfrac{1}{2}\\left(\\dfrac{1}{2}%s%s\\right) = \\dfrac{1}{4}%s%s$.' % (pE, pF, pP, pE, pP, pQ, pP, pQ)),
        ('Đoạn thẳng $%s%s$ gấp $3$ lần đoạn thẳng $%s%s$' % (pP, pQ, pF, pQ),
         'Sai. Ta có $\\dfrac{%s%s}{%s%s} = \\dfrac{%s}{%s} = \\dfrac{4}{3} \\neq 3$.' % (pP, pQ, pF, pQ, s_pq, s_fq)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
