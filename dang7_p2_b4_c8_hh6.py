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


def bt_dang7_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa = random.choice([2, 3, 4, 5])
    diff = random.choice([3, 5, 7])
    ob = oa + diff
    ab = diff
    am = Decimal(str(ab)) / Decimal('2')
    om = Decimal(str(oa)) + am
    s_am = _fmt_dec(am)
    s_om = _fmt_dec(om)
    noidungcauhoi = ('Trên tia $Ox$, lấy hai điểm phân biệt $%s$ và $%s$ sao cho $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pA, pB, pA, oa, pB, ob, pM, pA, pB))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $O$ và $%s$ và độ dài đoạn thẳng $%s%s = %d\\text{ cm}$' % (pA, pB, pA, pB, ab),
         'Đúng. Trên tia $Ox$, vì $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, oa, ob, pA, pB, pA, pB, pB, pA, ob, oa, ab)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, oa + ob),
         'Sai. Hai điểm $%s, %s$ cùng nằm trên tia $Ox$ với $O%s < O%s$ nên $%s%s = %d - %d = %d\\text{ cm}$, không phải phép cộng.' % (pA, pB, pA, pB, pA, pB, ob, oa, ab)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pM, s_am),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %s\\text{ (cm)}$.' % (pM, pA, pB, pA, pM, pM, pB, pA, pB, ab, s_am)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pB, ab),
         'Sai. Ta có $%s%s = \\dfrac{%s%s}{2} = %s\\text{ cm}$.' % (pM, pB, pA, pB, s_am)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $O%s$ bằng $%s\\text{ cm}$' % (pM, s_om),
         'Đúng. Vì $%s$ nằm giữa $O$ và $%s$, còn $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm giữa $O$ và $%s$. Do đó $O%s = O%s + %s%s = %d + %s = %s\\text{ (cm)}$.' % (pA, pB, pM, pA, pB, pA, pM, pM, pA, pA, pM, oa, s_am, s_om)),
        ('Độ dài đoạn thẳng $O%s$ bằng $%s\\text{ cm}$' % (pM, _fmt_dec(Decimal(str(ob)) / Decimal('2'))),
         'Sai. Vì $%s$ là trung điểm của $%s%s$ (không phải của $O%s$) nên $O%s = O%s + %s%s = %s\\text{ cm}$.' % (pM, pA, pB, pB, pM, pA, pA, pM, s_om)),
    )
    pair4 = (
        ('\\True Hệ thức $O%s = \\dfrac{O%s + O%s}{2}$ luôn đúng với giả thiết đã cho' % (pM, pA, pB),
         'Đúng. Ta tính được $\\dfrac{O%s + O%s}{2} = \\dfrac{%d + %d}{2} = %s\\text{ cm} = O%s$.' % (pA, pB, oa, ob, s_om, pM)),
        ('Điểm $%s$ nằm giữa hai điểm $O$ và $%s$' % (pM, pA),
         'Sai. Trên tia $Ox$, $O%s = %d\\text{ cm} < %s\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, không phải $%s$ nằm giữa $O$ và $%s$.' % (pA, oa, s_om, pM, pA, pM, pM, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
