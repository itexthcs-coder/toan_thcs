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


def bt_dang15_p3_b6_c8_hh6(self):
    # 4 goc: a1 = p1/q1 goc bet, a2 = p2/q2 goc vuong, a3 = p3/q3 goc bet, a4 = số cụ thể
    cands = [
        ('\\dfrac{1}{3} \\text{ góc bẹt}', 60),
        ('\\dfrac{1}{2} \\text{ góc vuông}', 45),
        ('\\dfrac{2}{3} \\text{ góc vuông}', 60),
        ('\\dfrac{3}{4} \\text{ góc bẹt}', 135),
        ('\\dfrac{2}{3} \\text{ góc bẹt}', 120),
        ('\\dfrac{5}{6} \\text{ góc bẹt}', 150),
        ('\\dfrac{7}{9} \\text{ góc bẹt}', 140),
        ('\\dfrac{5}{9} \\text{ góc bẹt}', 100),
    ]
    nhon_list = [c for c in cands if c[1] < 90]
    tu_list = [c for c in cands if c[1] > 90]
    chosen_nhon = random.sample(nhon_list, 2)
    chosen_tu = random.sample(tu_list, 2)
    items = chosen_nhon + chosen_tu
    random.shuffle(items)
    ask = random.choice(['nhọn', 'tù'])
    if ask == 'nhọn':
        ans = sum(v for _, v in chosen_nhon)
    else:
        ans = sum(v for _, v in chosen_tu)
    kq_str = str(ans)
    desc = ', '.join(['$\\widehat{G_%d} = %s$' % (i + 1, expr) for i, (expr, _) in enumerate(items)])
    noidungcauhoi = ('Cho bốn góc có số đo như sau: %s. Tính tổng số đo (theo đơn vị độ) của tất cả các góc %s trong bốn góc đã cho.' % (desc, ask))
    vals_txt = '; '.join(['$\\widehat{G_%d} = %d^\\circ$' % (i + 1, val) for i, (_, val) in enumerate(items)])
    picked_txt = ' + '.join(['%d^\\circ' % val for _, val in items if (ask == 'nhọn' and val < 90) or (ask == 'tù' and val > 90)])
    loigiai = ('Quy đổi số đo từng góc: %s.\\\\\nTổng số đo các góc %s là: $%s = %d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (vals_txt, ask, picked_txt, ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
