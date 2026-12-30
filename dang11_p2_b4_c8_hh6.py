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


def bt_dang11_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pC, pN, pB = pts
    ac = random.choice([3, 5, 7])
    cb = random.choice([4, 6, 8])
    ab = ac + cb
    mc = Decimal(str(ac)) / Decimal('2')
    cn = Decimal(str(cb)) / Decimal('2')
    mn = mc + cn
    s_mc = _fmt_dec(mc)
    s_cn = _fmt_dec(cn)
    s_mn = _fmt_dec(mn)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$ và điểm $%s$ nằm giữa hai điểm $%s, %s$ sao cho $%s%s = %d\\text{ cm}$. Gọi $%s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.' % (pA, pB, ab, pC, pA, pB, pA, pC, ac, pM, pN, pA, pC, pC, pB))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$ và $%s%s = %s\\text{ cm}$' % (pC, pB, cb, pN, pB, s_cn),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$; $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.' % (pC, pA, pB, pC, pB, pA, pB, pA, pC, ab, ac, cb, pN, pC, pB, pN, pB, cb, s_cn)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pC, pB, ab + ac),
         'Sai. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pC, pA, pB, pC, pB, pA, pB, pA, pC, ab, ac, cb)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pM, pN, s_mn),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = \\dfrac{%s%s}{2} + \\dfrac{%s%s}{2} = %s + %s = %s\\text{ (cm)}$.' % (pC, pM, pN, pM, pN, pM, pC, pC, pN, pA, pC, pC, pB, s_mc, s_cn, s_mn)),
        ('Độ dài đoạn thẳng $%s%s$ phụ thuộc vào vị trí của điểm $%s$ giữa $%s$ và $%s$' % (pM, pN, pC, pA, pB),
         'Sai. Với mọi vị trí điểm $%s$ nằm giữa $%s$ và $%s$, ta luôn có $%s%s = \\dfrac{%s%s + %s%s}{2} = \\dfrac{%s%s}{2} = %s\\text{ cm}$ không đổi.' % (pC, pA, pB, pM, pN, pA, pC, pC, pB, pA, pB, s_mn)),
    )
    pair3 = (
        ('\\True Tổng độ dài $%s%s + %s%s$ đúng bằng độ dài đoạn thẳng $%s%s$' % (pA, pM, pN, pB, pM, pN),
         'Đúng. Ta có $%s%s + %s%s = %s%s + %s%s = %s%s = %s\\text{ cm}$.' % (pA, pM, pN, pB, pM, pC, pC, pN, pM, pN, s_mn)),
        ('Đoạn thẳng $%s%s$ dài hơn đoạn thẳng $%s%s$' % (pM, pN, pA, pC) if mn < ac else 'Đoạn thẳng $%s%s$ ngắn hơn đoạn thẳng $%s%s$' % (pM, pN, pA, pC),
         'Sai. So sánh hai số đo ta có $%s%s = %s\\text{ cm}$ và $%s%s = %d\\text{ cm}$.' % (pM, pN, s_mn, pA, pC, ac)),
    )
    pair4 = (
        ('\\True Nếu cho $%s$ di chuyển đến vị trí sao cho $%s%s = %d\\text{ cm}$ ($%s$ vẫn nằm giữa $%s, %s$) thì $%s%s$ vẫn bằng $%s\\text{ cm}$' % (pC, pA, pC, 2, pC, pA, pB, pM, pN, s_mn),
         'Đúng. Vì $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %s\\text{ cm}$ chỉ phụ thuộc vào độ dài $%s%s$.' % (pM, pN, pA, pB, ab, s_mn, pA, pB)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pN, pM, pC),
         'Sai. Trên đoạn $%s%s$, thứ tự các điểm là $%s, %s, %s, %s, %s$ nên $%s$ nằm giữa $%s$ và $%s$.' % (pA, pB, pA, pM, pC, pN, pB, pC, pM, pN)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
